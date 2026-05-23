from django.db import models
from django.contrib.auth.models import User


class Ticket(models.Model):
    STATUS_CHOICES = [
        ("new", "Yeni"),
        ("in_review", "İncelemede"),
        ("assigned", "Atandı"),
        ("resolved", "Çözüldü"),
        ("closed", "Kapatıldı"),
    ]

    SEVERITY_CHOICES = [
        ("low", "Düşük"),
        ("medium", "Orta"),
        ("high", "Yüksek"),
        ("critical", "Kritik"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()

    reported_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="reported_tickets"
    )

    category = models.ForeignKey(
        "categories.IncidentCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tickets"
    )

    assigned_team = models.ForeignKey(
        "categories.ResponseTeam",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tickets"
    )

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES, default="medium")

    ai_summary = models.TextField(blank=True)
    ai_suggested_category = models.CharField(max_length=100, blank=True)
    ai_suggested_severity = models.CharField(max_length=20, blank=True)
    ai_suggested_team = models.CharField(max_length=100, blank=True)
    ai_suggested_action = models.TextField(blank=True)
    ai_confidence = models.FloatField(null=True, blank=True)

    manual_category = models.ForeignKey(
        "categories.IncidentCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="manual_tickets"
    )

    manual_severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        blank=True
    )

    manual_team = models.ForeignKey(
        "categories.ResponseTeam",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="manual_tickets"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def ai_matches_manual_decision(self):
        if not self.manual_severity:
            return False
        return self.ai_suggested_severity == self.manual_severity

    def __str__(self):
        return self.title


class TicketComment(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="comments"
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ticket.title} - {self.author.username}"


class TicketHistory(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="history"
    )
    changed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    old_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(max_length=20)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ticket.title}: {self.old_status} -> {self.new_status}"