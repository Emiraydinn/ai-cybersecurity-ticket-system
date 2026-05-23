from django import forms
from .models import Ticket, TicketComment


class TicketCreateForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["title", "description"]
        labels = {
            "title": "Olay Başlığı",
            "description": "Olay Açıklaması",
        }
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Örn: Şüpheli mail bildirimi"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Olayı detaylı şekilde açıklayın..."
            }),
        }


class TicketStaffUpdateForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["status", "manual_category", "manual_severity", "manual_team"]
        labels = {
            "status": "Durum",
            "manual_category": "Manuel Kategori",
            "manual_severity": "Manuel Ciddiyet",
            "manual_team": "Manuel Müdahale Ekibi",
        }


class TicketCommentForm(forms.ModelForm):
    class Meta:
        model = TicketComment
        fields = ["comment"]
        labels = {
            "comment": "Yorum",
        }
        widgets = {
            "comment": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Bu olay hakkında yorum ekleyin..."
            }),
        }