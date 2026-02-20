from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from .models import WhatsAppInbound

@csrf_exempt
def whatsapp_inbound(request):
    if request.method == "POST":
        from_no = request.POST.get("From")
        body = request.POST.get("Body")

        WhatsAppInbound.objects.create(
            from_number=from_no,
            message=body
        )

        return HttpResponse("OK")

    return HttpResponse("INVALID")
