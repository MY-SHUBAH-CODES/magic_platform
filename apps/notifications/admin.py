from django.contrib import admin
from .models import WhatsAppInbound

@admin.register(WhatsAppInbound)
class WhatsAppInboundAdmin(admin.ModelAdmin):
    list_display = (
        "from_number",
        "short_message",
        "received_at_ist",
        "received_at_utc",
    )
    readonly_fields = ("received_at_ist", "received_at_utc")

    def short_message(self, obj):
        return obj.message[:50]
