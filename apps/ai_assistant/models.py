from django.db import models


class AIAnalysisLog(models.Model):
    ticket = models.ForeignKey(
        "tickets.Ticket",
        on_delete=models.CASCADE,
        related_name="ai_logs"
    )
    input_text = models.TextField()
    output_json = models.JSONField()
    success = models.BooleanField(default=True)
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AI Log - Ticket #{self.ticket.id}"