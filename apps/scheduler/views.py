# apps/scheduler/views.py

from datetime import datetime
import pytz

from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import ScheduledEmail, ScheduledWhatsApp
from .tasks import send_scheduled_email, send_scheduled_whatsapp


# 🔥 Single source of truth: CLIENT LOCAL TIMEZONE
IST = pytz.timezone("Asia/Kolkata")


class ScheduleEmailAPI(APIView):
    """
    Client-provided time is ALWAYS treated as CLIENT LOCAL TIME (IST)
    Format: DD:MM:YYYY:HH:MM:SS
    """

    def post(self, request):
        try:
            raw_time = request.data.get("time")
            if not raw_time:
                return Response({"error": "Missing 'time' in request"}, status=400)

            # 1️⃣ Parse client time (NAIVE)
            naive_dt = datetime.strptime(raw_time, "%d:%m:%Y:%H:%M:%S")

            # 2️⃣ Attach CLIENT timezone (IST)
            scheduled_ist = IST.localize(naive_dt)

            # 3️⃣ Validate future time (compare in IST only)
            now_ist = timezone.now().astimezone(IST)
            if scheduled_ist <= now_ist:
                return Response(
                    {
                        "error": "Scheduled time must be in the future (client local time)",
                        "now_local": now_ist.strftime("%d:%m:%Y %H:%M:%S"),
                    },
                    status=400,
                )

            # 4️⃣ Save in DB (IST-aware datetime)
            email = ScheduledEmail.objects.create(
                user=request.user,
                to_email=request.data.get("to"),
                subject=request.data.get("subject", "No Subject"),
                body=request.data.get("body", ""),
                scheduled_at=scheduled_ist,
            )

            # 5️⃣ Convert to UTC for Celery ETA
            scheduled_utc = scheduled_ist.astimezone(pytz.UTC)

            send_scheduled_email.apply_async(
                args=[email.id],
                eta=scheduled_utc,
            )

            return Response(
                {
                    "status": "scheduled",
                    "client_time": raw_time,
                    "scheduled_ist": scheduled_ist.strftime("%d:%m:%Y %H:%M:%S"),
                    "scheduled_utc": scheduled_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
                }
            )

        except ValueError:
            return Response(
                {"error": "Time format must be DD:MM:YYYY:HH:MM:SS"},
                status=400,
            )
        except Exception as e:
            return Response({"error": str(e)}, status=500)


class ScheduleWhatsAppAPI(APIView):
    """
    Client-provided time is ALWAYS treated as CLIENT LOCAL TIME (IST)
    Format: DD:MM:YYYY:HH:MM:SS
    """

    def post(self, request):
        try:
            raw_time = request.data.get("time")
            if not raw_time:
                return Response({"error": "Missing 'time' in request"}, status=400)

            # 1️⃣ Parse client time (NAIVE)
            naive_dt = datetime.strptime(raw_time, "%d:%m:%Y:%H:%M:%S")

            # 2️⃣ Attach CLIENT timezone (IST)
            scheduled_ist = IST.localize(naive_dt)

            # 3️⃣ Validate future time (IST vs IST)
            now_ist = timezone.now().astimezone(IST)
            if scheduled_ist <= now_ist:
                return Response(
                    {
                        "error": "Scheduled time must be in the future (client local time)",
                        "now_local": now_ist.strftime("%d:%m:%Y %H:%M:%S"),
                    },
                    status=400,
                )

            # 4️⃣ Save in DB (IST)
            msg = ScheduledWhatsApp.objects.create(
                user=request.user,
                to_number=request.data.get("to"),
                message=request.data.get("message"),
                scheduled_at=scheduled_ist,
            )

            # 5️⃣ Convert to UTC for Celery
            scheduled_utc = scheduled_ist.astimezone(pytz.UTC)

            send_scheduled_whatsapp.apply_async(
                args=[msg.id],
                eta=scheduled_utc,
            )

            return Response(
                {
                    "status": "scheduled",
                    "client_time": raw_time,
                    "scheduled_ist": scheduled_ist.strftime("%d:%m:%Y %H:%M:%S"),
                    "scheduled_utc": scheduled_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
                }
            )

        except ValueError:
            return Response(
                {"error": "Time format must be DD:MM:YYYY:HH:MM:SS"},
                status=400,
            )
        except Exception as e:
            return Response({"error": str(e)}, status=500)
