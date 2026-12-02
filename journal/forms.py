# journal/forms.py
from django import forms
from .models import Group, Student, Grade, Teacher, Subject, Parent


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'subjects']


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['user', 'group']


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['value', 'student']

    def __init__(self, *args, **kwargs):
        group = kwargs.pop('group', None)
        super().__init__(*args, **kwargs)

        if group:
            self.fields['student'].queryset = Student.objects.filter(group=group).order_by('user__last_name')


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['user', 'born_date']


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['title', 'teachers']

class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['user', 'children']