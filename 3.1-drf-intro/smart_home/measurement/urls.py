from django.urls import path

from . import views

urlpatterns = [
    path('sensors/', views.SensorListCreateAPIView.as_view(), name='sensor-list-create'),
    path('sensors/<int:pk>/', views.SensorDetailAPIView.as_view(), name='sensor-detail'),
    path('measurements/', views.MeasurementCreateAPIView.as_view(), name='measurement-create'),
]
