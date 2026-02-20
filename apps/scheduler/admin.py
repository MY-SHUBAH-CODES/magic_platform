from django.contrib import admin
from django.utils import timezone
from datetime import timezone as dt_timezone
from .models import ScheduledWhatsApp, ScheduledEmail


DATE_FMT = "%d:%m:%Y %H:%M:%S"


@admin.register(ScheduledWhatsApp)
class ScheduledWhatsAppAdmin(admin.ModelAdmin):
    list_display = (
        "to_number",
        "message",
        "scheduled_ist",
        "scheduled_utc",
        "sent",
        "sent_ist",
        "sent_utc",
    )

    # ✅ Scheduled IST
    def scheduled_ist(self, obj):
        if obj.scheduled_at:
            ist_time = timezone.localtime(obj.scheduled_at)
            return ist_time.strftime(DATE_FMT)
        return "-"
    scheduled_ist.short_description = "Scheduled IST"

    # ✅ Scheduled UTC
    def scheduled_utc(self, obj):
        if obj.scheduled_at:
            utc_time = obj.scheduled_at.astimezone(dt_timezone.utc)
            return utc_time.strftime(DATE_FMT) + " UTC"
        return "-"
    scheduled_utc.short_description = "Scheduled UTC"

    # ✅ Sent IST
    def sent_ist(self, obj):
        if obj.sent_at:
            ist_time = timezone.localtime(obj.sent_at)
            return ist_time.strftime(DATE_FMT)
        return "-"
    sent_ist.short_description = "Sent IST"

    # ✅ Sent UTC
    def sent_utc(self, obj):
        if obj.sent_at:
            utc_time = obj.sent_at.astimezone(dt_timezone.utc)
            return utc_time.strftime(DATE_FMT) + " UTC"
        return "-"
    sent_utc.short_description = "Sent UTC"


@admin.register(ScheduledEmail)
class ScheduledEmailAdmin(admin.ModelAdmin):
    list_display = (
        "to_email",
        "scheduled_ist",
        "scheduled_utc",
        "sent",
        "sent_ist",
        "sent_utc",
    )

    def scheduled_ist(self, obj):
        if obj.scheduled_at:
            return timezone.localtime(obj.scheduled_at).strftime(DATE_FMT)
        return "-"

    def scheduled_utc(self, obj):
        if obj.scheduled_at:
            return obj.scheduled_at.astimezone(dt_timezone.utc).strftime(DATE_FMT) + " UTC"
        return "-"

    def sent_ist(self, obj):
        if obj.sent_at:
            return timezone.localtime(obj.sent_at).strftime(DATE_FMT)
        return "-"

    def sent_utc(self, obj):
        if obj.sent_at:
            return obj.sent_at.astimezone(dt_timezone.utc).strftime(DATE_FMT) + " UTC"
        return "-"
