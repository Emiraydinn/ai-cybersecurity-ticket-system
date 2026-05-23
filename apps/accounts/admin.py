from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "team")
    list_filter = ("role", "team")
    search_fields = ("user__username",)