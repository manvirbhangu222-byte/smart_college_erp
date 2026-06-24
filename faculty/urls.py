from django.urls import path
from . import views

from .views import (
    faculty_dashboard,
    mark_attendance,
    upload_marks,
    performance_analytics,
)

urlpatterns = [

    path(
        'dashboard/',
        faculty_dashboard,
        name='faculty_dashboard'
    ),

    path(
        'attendance/',
        mark_attendance,
        name='mark_attendance'
    ),

    path(
        'marks/',
        upload_marks,
        name='upload_marks'
    ),

    path(
        'performance-analytics/',
        performance_analytics,
        name='performance_analytics'
    ),

    path(
        'camera-attendance/',
        views.camera_attendance,
        name='camera_attendance'
    ),

    path(
        'analytics/pdf/',
        views.download_analytics_pdf,
        name='download_analytics_pdf'
    ),
]