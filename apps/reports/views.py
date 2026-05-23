from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .services import get_dashboard_statistics


def user_is_staff_or_admin(user):
    if not hasattr(user, "profile"):
        return False
    return user.profile.role in ["staff", "admin"]


@login_required
def dashboard_view(request):
    if not user_is_staff_or_admin(request.user):
        return render(request, "reports/access_denied.html")

    statistics = get_dashboard_statistics()

    return render(request, "reports/dashboard.html", statistics)