from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.student_dashboard, name='student-dashboard'),
    path('marks/', views.view_marks, name='student-marks'),
    path('attendance/', views.view_attendance, name='student-attendance'),
    path('announcements/', views.view_announcements, name='student-announcements'),
]
