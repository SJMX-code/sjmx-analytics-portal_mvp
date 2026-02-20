from django.db import models


class CaptureRecord(models.Model):
    captured_at = models.DateTimeField()
    pasta = models.CharField(max_length=80)
    ph = models.DecimalField(max_digits=4, decimal_places=2)
    gasto = models.PositiveIntegerField()
    carga = models.PositiveIntegerField()
    pulsaciones = models.PositiveIntegerField()
    observaciones = models.TextField(blank=True)
    pelabilidad = models.CharField(max_length=40, blank=True)
    textura = models.CharField(max_length=40, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["captured_at", "id"]

    def __str__(self):
        return f"{self.captured_at} - {self.pasta} - pH {self.ph}"
