from .models import Ticket, TicketHistory


def create_ticket(user, title, description):
    """
    Yeni ticket oluşturur.
    İş mantığı views.py yerine burada tutulur.
    """

    ticket = Ticket.objects.create(
        title=title,
        description=description,
        reported_by=user,
    )

    return ticket


def update_ticket_by_staff(ticket, user, status, manual_category, manual_severity, manual_team):
    """
    Yetkili personelin ticket üzerinde manuel karar vermesini sağlar.
    Resolved veya closed durumundaki ticket tekrar güncellenemez.

    Staff tarafından seçilen manuel kategori, ciddiyet ve ekip aynı zamanda
    ticket'ın gerçek kategori, ciddiyet ve atanmış ekip alanlarına da yazılır.
    """

    if ticket.status in ["resolved", "closed"]:
        raise ValueError("Çözülmüş veya kapatılmış olay tekrar güncellenemez.")

    old_status = ticket.status

    ticket.status = status

    ticket.manual_category = manual_category
    ticket.manual_severity = manual_severity
    ticket.manual_team = manual_team

    if manual_category:
        ticket.category = manual_category

    if manual_severity:
        ticket.severity = manual_severity

    if manual_team:
        ticket.assigned_team = manual_team

    ticket.save()

    if old_status != status:
        TicketHistory.objects.create(
            ticket=ticket,
            changed_by=user,
            old_status=old_status,
            new_status=status,
            note="Yetkili personel tarafından durum güncellendi."
        )

    return ticket