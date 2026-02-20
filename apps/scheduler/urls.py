from django.urls import path
from .views import ScheduleEmailAPI, ScheduleWhatsAppAPI

urlpatterns = [
    path('schedule-email/', ScheduleEmailAPI.as_view(), name='schedule-email'),
    path('schedule-whatsapp/', ScheduleWhatsAppAPI.as_view(), name='schedule-whatsapp'),
]
