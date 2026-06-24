from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_dashboard, name='admin-dashboard'),

    path('students/', views.student_list, name='admin-students'),
    path('students/add/', views.student_create, name='student-add'),
    path('students/edit/<int:id>/', views.student_edit, name='student-edit'),
    path('students/delete/<int:id>/', views.student_delete, name='student-delete'),

    path('faculty/', views.faculty_list, name='admin-faculty'),
    path('faculty/add/', views.faculty_create, name='faculty-add'),
    path('faculty/edit/<int:id>/', views.faculty_edit, name='faculty-edit'),
    path('faculty/delete/<int:id>/', views.faculty_delete, name='faculty-delete'),
]
