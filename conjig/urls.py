from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def home_view(request):
    return render(request, "home.html")


urlpatterns = [
    path("", home_view, name="home"),
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("tickets/", include("apps.tickets.urls")),
    path("reports/", include("apps.reports.urls")),
]