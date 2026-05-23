from django.urls import path
from . import views


urlpatterns = [
    path("", views.ticket_list_view, name="ticket_list"),
    path("create/", views.ticket_create_view, name="ticket_create"),
    path("<int:ticket_id>/", views.ticket_detail_view, name="ticket_detail"),
    path("<int:ticket_id>/update/", views.ticket_staff_update_view, name="ticket_staff_update"),
    path("<int:ticket_id>/comment/", views.ticket_comment_create_view, name="ticket_comment_create"),
]