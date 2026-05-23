from django.contrib import admin
from .models import Ticket, TicketComment, TicketHistory


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "reported_by", "status", "severity", "assigned_team", "created_at")
    list_filter = ("status", "severity", "assigned_team", "category")
    search_fields = ("title", "description")


@admin.register(TicketComment)
class TicketCommentAdmin(admin.ModelAdmin):
    list_display = ("ticket", "author", "created_at")
    search_fields = ("ticket__title", "comment")


@admin.register(TicketHistory)
class TicketHistoryAdmin(admin.ModelAdmin):
    list_display = ("ticket", "old_status", "new_status", "changed_by", "created_at")
    list_filter = ("new_status",)