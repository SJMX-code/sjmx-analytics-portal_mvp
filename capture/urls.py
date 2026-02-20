from django.urls import path

from .views import (
    CaptureRecordListCreateAPIView,
    ControlSeriesAPIView,
    DashboardView,
)

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("api/captures/", CaptureRecordListCreateAPIView.as_view(), name="capture-list-create"),
    path("api/control-series/", ControlSeriesAPIView.as_view(), name="control-series"),
]
