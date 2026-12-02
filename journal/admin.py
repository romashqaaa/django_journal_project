from django.contrib import admin
from .models import Group, Student, Teacher, Subject, Grade, Attendance, Parent


class GroupAdmin(admin.ModelAdmin):
    filter_horizontal = ('subjects',)  # Удобный виджет для ManyToMany

class ParentAdmin(admin.ModelAdmin):
    filter_horizontal = ('children',)

admin.site.register(Group, GroupAdmin)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Subject)
admin.site.register(Grade)
admin.site.register(Attendance)
admin.site.register(Parent, ParentAdmin)
admin.site.site_header = "Электронный журнал"
admin.site.site_title = "Админ-панель — Электронный журнал"
admin.site.index_title = "Управление учебным процессом"