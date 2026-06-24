from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.db.models import Avg
from reportlab.pdfgen import canvas
import json

from .models import Faculty
from students.models import Student, Attendance, Marks
from .camera_attendance import start_camera_attendance

# =========================
# FACULTY DASHBOARD
# =========================

@login_required
def faculty_dashboard(request):

    faculty = Faculty.objects.get(user=request.user)

    return render(
        request,
        'faculty/dashboard.html',
        {
            'faculty': faculty
        }
    )


# =========================
# ATTENDANCE MODULE
# =========================

@login_required
def mark_attendance(request):

    students = Student.objects.all()

    if request.method == 'POST':

        date = request.POST.get('date')
        subject = request.POST.get('subject')

        for student in students:

            status = request.POST.get(f'status_{student.id}')

            # Prevent empty save
            if status:

                Attendance.objects.create(
                    student=student,
                    date=date,
                    subject=subject,
                    status=status
                )

        return redirect('mark_attendance')

    # Show saved attendance
    attendance_records = Attendance.objects.all().order_by('-date')

    return render(
        request,
        'faculty/attendance.html',
        {
            'students': students,
            'attendance_records': attendance_records
        }
    )


# =========================
# MARKS MODULE
# =========================

@login_required
def upload_marks(request):

    students = Student.objects.all()

    if request.method == 'POST':

        subject = request.POST.get('subject')
        exam = request.POST.get('exam')

        for student in students:

            marks = request.POST.get(f'marks_{student.id}')

            if marks:

                Marks.objects.create(
                    student=student,
                    subject=subject,
                    exam=exam,
                    marks=marks
                )

        return redirect('upload_marks')

    # Show saved marks
    marks_records = Marks.objects.all().order_by('-id')

    return render(
        request,
        'faculty/marks.html',
        {
            'students': students,
            'marks_records': marks_records
        }
    )


# =========================
# AI PERFORMANCE ANALYTICS
# =========================

@login_required
def performance_analytics(request):

    analytics_data = []

    students = Student.objects.all()

    for student in students:

        # ======================
        # ATTENDANCE ANALYSIS
        # ======================

        total_classes = Attendance.objects.filter(
            student=student
        ).count()

        present_classes = Attendance.objects.filter(
            student=student,
            status='Present'
        ).count()

        attendance_percentage = (
            (present_classes / total_classes) * 100
            if total_classes > 0 else 0
        )

        # ======================
        # MARKS ANALYSIS
        # ======================

        avg_marks = Marks.objects.filter(
            student=student
        ).aggregate(avg=Avg('marks'))['avg']

        avg_marks = avg_marks if avg_marks else 0

        # ======================
        # TREND ANALYSIS
        # ======================

        recent_marks = Marks.objects.filter(
            student=student
        ).order_by('-id')[:2]

        trend = "Stable"

        if len(recent_marks) == 2:

            if recent_marks[0].marks < recent_marks[1].marks:
                trend = "Declining"

            elif recent_marks[0].marks > recent_marks[1].marks:
                trend = "Improving"

        # ======================
        # AI RISK ANALYSIS
        # ======================

        if attendance_percentage < 75 and avg_marks < 40:

            risk = "High Risk"
            color = "danger"

        elif attendance_percentage < 75 or avg_marks < 50:

            risk = "Moderate Risk"
            color = "warning"

        else:

            risk = "Safe"
            color = "success"

        # ======================
        # ALERT SYSTEM
        # ======================

        alert = None

        if risk == "High Risk":

            alert = "Immediate academic intervention required"

        # ======================
        # FINAL DATA
        # ======================

        analytics_data.append({

            'student': student,
            'attendance': round(attendance_percentage, 2),
            'marks': round(avg_marks, 2),
            'risk': risk,
            'color': color,
            'alert': alert,
            'trend': trend

        })

    return render(

        request,
        'faculty/performance_analytics.html',

        {
            'analytics': analytics_data,

            # IMPORTANT FOR CHARTS
            'names': json.dumps(
                [str(a['student']) for a in analytics_data]
            ),

            'marks': json.dumps(
                [a['marks'] for a in analytics_data]
            ),

            'attendance': json.dumps(
                [a['attendance'] for a in analytics_data]
            ),
        }
    )


# =========================
# PDF REPORT DOWNLOAD
# =========================

@login_required
def download_analytics_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename="AI_Student_Analytics_Report.pdf"'

    p = canvas.Canvas(response)

    # Title
    p.setFont("Helvetica-Bold", 18)

    p.drawString(
        120,
        800,
        "AI-Based Student Performance Analytics"
    )

    # Heading
    p.setFont("Helvetica-Bold", 12)

    p.drawString(50, 760, "Student")
    p.drawString(220, 760, "Attendance")
    p.drawString(340, 760, "Marks")
    p.drawString(450, 760, "Risk")

    y = 730

    students = Student.objects.all()

    for student in students:

        # Attendance
        total_classes = Attendance.objects.filter(
            student=student
        ).count()

        present_classes = Attendance.objects.filter(
            student=student,
            status='Present'
        ).count()

        attendance_percentage = (
            (present_classes / total_classes) * 100
            if total_classes > 0 else 0
        )

        # Marks
        avg_marks = Marks.objects.filter(
            student=student
        ).aggregate(avg=Avg('marks'))['avg']

        avg_marks = avg_marks if avg_marks else 0

        # Risk
        if attendance_percentage < 75 and avg_marks < 40:
            risk = "High Risk"

        elif attendance_percentage < 75 or avg_marks < 50:
            risk = "Moderate"

        else:
            risk = "Safe"

        # PDF Content
        p.setFont("Helvetica", 11)

        p.drawString(50, y, str(student))
        p.drawString(230, y, f"{round(attendance_percentage,2)}%")
        p.drawString(350, y, f"{round(avg_marks,2)}")
        p.drawString(450, y, risk)

        y -= 25

        # New page if needed
        if y < 80:

            p.showPage()

            y = 800

    p.save()

 

    start_camera_attendance()

    return redirect('faculty_dashboard')
from .camera_attendance import start_camera_attendance


@login_required
def camera_attendance(request):

    start_camera_attendance()

    return redirect('faculty_dashboard')