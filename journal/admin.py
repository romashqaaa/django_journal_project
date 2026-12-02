from django.contrib import admin
from .models import Group, Student, Teacher, Subject, Grade, Attendance


class GroupAdmin(admin.ModelAdmin):
    filter_horizontal = ('subjects',)  # Удобный виджет для ManyToMany


admin.site.register(Group, GroupAdmin)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Subject)
admin.site.register(Grade)
admin.site.register(Attendance)
admin.site.site_header = "Электронный журнал"
admin.site.site_title = "Админ-панель — Электронный журнал"
admin.site.index_title = "Управление учебным процессом"