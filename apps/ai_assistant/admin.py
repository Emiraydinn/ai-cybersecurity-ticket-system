from django.contrib import admin
from .models import AIAnalysisLog


@admin.register(AIAnalysisLog)
class AIAnalysisLogAdmin(admin.ModelAdmin):
    list_display = ("ticket", "success", "created_at")
    list_filter = ("success",)
    search_fields = ("input_text", "error_message")