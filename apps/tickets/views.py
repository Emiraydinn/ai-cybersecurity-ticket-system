from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Ticket
from .forms import TicketCreateForm, TicketStaffUpdateForm, TicketCommentForm
from .services import create_ticket, update_ticket_by_staff
from apps.ai_assistant.services import analyze_and_log_ticket


def user_is_staff_or_admin(user):
    if not hasattr(user, "profile"):
        return False
    return user.profile.role in ["staff", "admin"]

def user_can_view_ticket(user, ticket):
    if not hasattr(user, "profile"):
        return ticket.reported_by == user

    if user.profile.role == "admin":
        return True

    if user.profile.role == "staff":
        return ticket.status == "new" or ticket.assigned_team == user.profile.team

    return ticket.reported_by == user


@login_required
def ticket_list_view(request):
    user = request.user

    if hasattr(user, "profile") and user.profile.role == "admin":
        tickets = Ticket.objects.all().order_by("-created_at")

    elif hasattr(user, "profile") and user.profile.role == "staff":
        tickets = Ticket.objects.filter(
            assigned_team=user.profile.team
        ) | Ticket.objects.filter(
            status="new"
        )

        tickets = tickets.distinct().order_by("-created_at")

    else:
        tickets = Ticket.objects.filter(reported_by=user).order_by("-created_at")

    status = request.GET.get("status")
    severity = request.GET.get("severity")

    if status:
        tickets = tickets.filter(status=status)

    if severity:
        tickets = tickets.filter(severity=severity)

    context = {
        "tickets": tickets,
        "status": status,
        "severity": severity,
        "status_choices": Ticket.STATUS_CHOICES,
        "severity_choices": Ticket.SEVERITY_CHOICES,
    }

    return render(request, "tickets/ticket_list.html", context)


@login_required
def ticket_create_view(request):
    if request.method == "POST":
        form = TicketCreateForm(request.POST)

        if form.is_valid():
            ticket = create_ticket(
                user=request.user,
                title=form.cleaned_data["title"],
                description=form.cleaned_data["description"],
            )

            analyze_and_log_ticket(ticket)

            messages.success(request, "Olay bildirimi başarıyla oluşturuldu ve AI analizi yapıldı.")
            return redirect("ticket_detail", ticket_id=ticket.id)

    else:
        form = TicketCreateForm()

    return render(request, "tickets/ticket_create.html", {"form": form})


@login_required
def ticket_detail_view(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if not user_can_view_ticket(request.user, ticket):
        messages.error(request, "Bu olayı görüntüleme yetkiniz yok.")
        return redirect("ticket_list")

    comment_form = TicketCommentForm()
    staff_form = None

    if user_is_staff_or_admin(request.user):
        staff_form = TicketStaffUpdateForm(instance=ticket)

    context = {
        "ticket": ticket,
        "comment_form": comment_form,
        "staff_form": staff_form,
        "is_staff_or_admin": user_is_staff_or_admin(request.user),
    }

    return render(request, "tickets/ticket_detail.html", context)


@login_required
def ticket_staff_update_view(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if not user_is_staff_or_admin(request.user):
        messages.error(request, "Bu işlemi yapma yetkiniz yok.")
        return redirect("ticket_detail", ticket_id=ticket.id)

    if request.method == "POST":
        form = TicketStaffUpdateForm(request.POST, instance=ticket)

        if form.is_valid():
            try:
                update_ticket_by_staff(
                    ticket=ticket,
                    user=request.user,
                    status=form.cleaned_data["status"],
                    manual_category=form.cleaned_data["manual_category"],
                    manual_severity=form.cleaned_data["manual_severity"],
                    manual_team=form.cleaned_data["manual_team"],
                )
                messages.success(request, "Olay başarıyla güncellendi.")

            except ValueError as error:
                messages.error(request, str(error))

    return redirect("ticket_detail", ticket_id=ticket.id)


@login_required
def ticket_comment_create_view(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if not user_can_view_ticket(request.user, ticket):
        messages.error(request, "Bu olaya yorum ekleme yetkiniz yok.")
        return redirect("ticket_list")

    if request.method == "POST":
        form = TicketCommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.ticket = ticket
            comment.author = request.user
            comment.save()
            messages.success(request, "Yorum eklendi.")

    return redirect("ticket_detail", ticket_id=ticket.id)
    