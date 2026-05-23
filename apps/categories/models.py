from django.db import models


class ResponseTeam(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class IncidentCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    default_team = models.ForeignKey(
        ResponseTeam,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="categories"
    )

    def __str__(self):
        return self.name