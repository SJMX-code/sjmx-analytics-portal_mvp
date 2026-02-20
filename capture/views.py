from django.views.generic import TemplateView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CaptureRecord
from .serializers import CaptureRecordSerializer

CONTROL_LIMITS = {
    "LSE": 3.32,
    "LSC": 3.26,
    "STD": 3.20,
    "LIC": 3.14,
    "LIE": 3.08,
}


class DashboardView(TemplateView):
    template_name = "capture/dashboard.html"


class CaptureRecordListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CaptureRecordSerializer

    def get_queryset(self):
        queryset = CaptureRecord.objects.all().order_by("-captured_at", "-id")
        limit = self.request.query_params.get("limit")
        if limit and limit.isdigit():
            queryset = queryset[: int(limit)]
        return queryset


class ControlSeriesAPIView(APIView):
    def get(self, request):
        rows = list(
            CaptureRecord.objects.all()
            .order_by("captured_at", "id")
            .values("captured_at", "ph", "pasta")
        )
        points = [[row["captured_at"], float(row["ph"])] for row in rows]
        return Response(
            {
                "limits": CONTROL_LIMITS,
                "points": points,
                "labels": [row["pasta"] for row in rows],
            }
        )
