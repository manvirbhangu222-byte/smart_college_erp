from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Student


@login_required
def student_dashboard(request):
    student = Student.objects.get(user=request.user)

    return render(
        request,
        'students/dashboard.html',
        {
            'student': student,
            'attendance': 85
        }
    )


@login_required
def view_marks(request):
    return render(request, 'students/marks.html')


@login_required
def view_attendance(request):
    return render(request, 'students/attendance.html')


@login_required
def view_announcements(request):
    return render(request, 'students/announcements.html')