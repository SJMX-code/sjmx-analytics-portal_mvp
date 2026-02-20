from django.contrib import admin

from .models import CaptureRecord


@admin.register(CaptureRecord)
class CaptureRecordAdmin(admin.ModelAdmin):
    list_display = ("captured_at", "pasta", "ph", "gasto", "carga", "pulsaciones")
    search_fields = ("pasta", "observaciones")
    list_filter = ("pasta", "captured_at")
