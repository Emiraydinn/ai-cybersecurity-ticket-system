from django.contrib import admin
from .models import ResponseTeam, IncidentCategory


@admin.register(ResponseTeam)
class ResponseTeamAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(IncidentCategory)
class IncidentCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "default_team")
    search_fields = ("name",)
    list_filter = ("default_team",)