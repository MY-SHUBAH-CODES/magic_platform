from django.urls import path
from .views import whatsapp_inbound

urlpatterns = [
    path("whatsapp/inbound/", whatsapp_inbound),
]
