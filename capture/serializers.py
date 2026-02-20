from rest_framework import serializers

from .models import CaptureRecord


class CaptureRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = CaptureRecord
        fields = [
            "id",
            "captured_at",
            "pasta",
            "ph",
            "gasto",
            "carga",
            "pulsaciones",
            "observaciones",
            "pelabilidad",
            "textura",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]
