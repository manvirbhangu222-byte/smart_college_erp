from django.contrib.auth.models import User
from django.shortcuts import redirect

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from accounts.models import Profile
from students.models import Student
from faculty.models import Faculty
from django.db.models import Avg

@login_required
@login_required
def admin_dashboard(request):

    profile = Profile.objects.get(user=request.user)

    if profile.role != 'admin':
        return HttpResponseForbidden("You are not allowed here")

    # COUNTS
    students_count = Student.objects.count()
    faculty_count = Faculty.objects.count()

    from students.models import Attendance, Marks

    attendance_count = Attendance.objects.count()
    marks_count = Marks.objects.count()

    # RECENT DATA
    recent_students = Student.objects.all().order_by('-id')[:5]
    recent_faculty = Faculty.objects.all().order_by('-id')[:5]

    # RISK STUDENTS
    risk_students = []

    students = Student.objects.all()

    for student in students:

        total_classes = Attendance.objects.filter(student=student).count()

        present_classes = Attendance.objects.filter(
            student=student,
            status=True
        ).count()

        attendance_percentage = (
            (present_classes / total_classes) * 100
            if total_classes > 0 else 0
        )

        avg_marks = Marks.objects.filter(
            student=student
        ).aggregate(avg=Avg('marks'))['avg']

        avg_marks = avg_marks if avg_marks else 0

        if attendance_percentage < 75 or avg_marks < 50:

            risk_students.append({
                'student': student,
                'attendance': round(attendance_percentage, 2),
                'marks': round(avg_marks, 2),
            })

    # CHART DATA
    chart_labels = [
        "Students",
        "Faculty",
        "Attendance",
        "Marks"
    ]

    chart_data = [
        students_count,
        faculty_count,
        attendance_count,
        marks_count
    ]

    import json

    return render(request, 'admin/dashboard.html', {

        'students_count': students_count,
        'faculty_count': faculty_count,
        'attendance_count': attendance_count,
        'marks_count': marks_count,

        'recent_students': recent_students,
        'recent_faculty': recent_faculty,

        'risk_students': risk_students,

        'chart_labels': json.dumps(chart_labels),
        'chart_data': json.dumps(chart_data),
    })

@login_required
def student_list(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden("Admins only")

    students = Student.objects.all()
    return render(request, 'admin/students/list.html', {
        'students': students
    })


@login_required
def student_create(request):

    profile = Profile.objects.get(user=request.user)

    if profile.role != 'admin':
        return HttpResponseForbidden()

    error = None

    if request.method == 'POST':

        username = request.POST.get('username')

        if User.objects.filter(username=username).exists():

            error = "Username already exists"

        else:

            # CREATE USER
            user = User.objects.create_user(
                username=username,
                password=request.POST.get('password')
            )

            # CREATE STUDENT WITH FACE IMAGE
            Student.objects.create(

                user=user,

                roll_no=request.POST.get('roll_no'),

                course=request.POST.get('course'),

                semester=request.POST.get('semester'),

                section=request.POST.get('section'),

                face_image=request.FILES.get('face_image')

            )

            return redirect('admin-students')

    return render(
        request,
        'admin/students/add.html',
        {
            'error': error
        }
    )

from django.shortcuts import get_object_or_404

@login_required
def student_edit(request, id):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden()

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.roll_no = request.POST.get('roll_no')
        student.course = request.POST.get('course')
        student.semester = request.POST.get('semester')
        student.section = request.POST.get('section')
        student.save()
        return redirect('admin-students')

    return render(request, 'admin/students/edit.html', {'student': student})


@login_required
def student_delete(request, id):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden()

    Student.objects.get(id=id).delete()
    return redirect('admin-students')


# ================= FACULTY CRUD =================

@login_required
def faculty_list(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden()

    faculties = Faculty.objects.all()
    return render(request, 'admin/faculty/list.html', {
        'faculties': faculties
    })


@login_required
def faculty_create(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden()

    error = None

    if request.method == 'POST':
        username = request.POST.get('username')

        if User.objects.filter(username=username).exists():
            error = "Username already exists"
        else:
            user = User.objects.create_user(
                username=username,
                password=request.POST.get('password')
            )

            Faculty.objects.create(
                user=user,
                department=request.POST.get('department'),
                subject=request.POST.get('subject')
            )

            return redirect('admin-faculty')

    return render(request, 'admin/faculty/add.html', {'error': error})


@login_required
def faculty_edit(request, id):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden()

    faculty = get_object_or_404(Faculty, id=id)

    if request.method == 'POST':
        faculty.department = request.POST.get('department')
        faculty.subject = request.POST.get('subject')
        faculty.save()
        return redirect('admin-faculty')

    return render(request, 'admin/faculty/edit.html', {'faculty': faculty})


@login_required
def faculty_delete(request, id):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'admin':
        return HttpResponseForbidden()

    Faculty.objects.get(id=id).delete()
    return redirect('admin-faculty')
