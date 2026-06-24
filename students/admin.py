from django.contrib import admin
from .models import Student



from .models import Attendance

from django.contrib import admin
from .models import Student, Attendance, Marks

admin.site.register(Student)
admin.site.register(Attendance)
admin.site.register(Marks)
