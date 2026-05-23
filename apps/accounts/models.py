from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    ROLE_CHOICES = [
        ("user", "Normal Kullanıcı"),
        ("staff", "Yetkili Personel"),
        ("admin", "Admin"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="user")
    team = models.ForeignKey(
        "categories.ResponseTeam",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="members"
    )

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"