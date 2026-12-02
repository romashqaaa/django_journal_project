from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy, reverse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import generic
from django.views import View
from .models import Group, Student, Teacher, Subject, Grade, Parent
from .forms import GroupForm, StudentForm, GradeForm, TeacherForm, SubjectForm, ParentForm
from .mixins import TeacherRequiredMixin, DeanRequiredMixin, StudentRequiredMixin, StudentOrTeacherRequiredMixin, ParentRequiredMixin
from users.forms import CustomUserCreationForm
from collections import OrderedDict
from django.contrib.auth.decorators import login_required
from users.models import CustomUser


# Create your views here.
def index_view(request):
    return render(request, 'journal/index.html')


def contacts_view(request):
    return render(request, 'journal/contacts.html')


def about_view(request):
    return render(request, 'journal/about.html')


def students_view(request):
    students_all = Student.objects.all()
    context = {
        'page_title': 'Список студентов',
        'students': students_all,
    }
    return render(request, 'journal/students.html', context)


def groups_view(request):
    all_groups = Group.objects.all()
    context = {
        'page_title': 'Список учебных групп',
        'groups_list': all_groups,
    }
    return render(request, 'journal/groups.html', context)


def group_detail_view(request, group_id):
    group = get_object_or_404(Group, pk=group_id)
    students = Student.objects.filter(group=group)

    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            Grade.objects.create(
                value=form.cleaned_data['value'],
                student=form.cleaned_data['student'],
                subject=form.cleaned_data['subject'],
            )
            return redirect('group_detail', pk=group.id)
    else:
        form = GradeForm()

    form.fields['student'].queryset = students
    grades = Grade.objects.filter(student__in=students)

    context = {
        'group': group,
        'students': students,
        'form': form,
        'grades': grades,
    }

    return render(request, 'journal/group_detail.html', context)


def student_detail_view(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    context = {
        'student': student,
    }
    return render(request, 'journal/student_detail.html', context)


def group_add_view(request):
    if request.method == 'POST':
        form = GroupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('groups')
    else:
        form = GroupForm()

    context = {
        'form': form
    }
    return render(request, 'journal/group_add.html', context)


def group_edit_view(request, group_id):
    group = get_object_or_404(Group, pk=group_id)
    if request.method == 'POST':
        form = GroupForm(request.POST, instance=group)
        if form.is_valid():
            form.save()
            return redirect('group_detail', pk=group.id)
    else:
        form = GroupForm(instance=group)

    context = {
        'form': form,
        'group': group,
    }
    return render(request, 'journal/group_form.html', context)


def student_edit_view(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"Студент '{student.last_name} {student.first_name}' успешно обновлен!")
            return redirect('student_detail', pk=student.id)
    else:
        form = StudentForm(instance=student)

    context = {
        'form': form,
        'student': student,
    }
    return render(request, 'journal/student_form.html', context)


def group_delete_view(request, group_id):
    group = get_object_or_404(Group, pk=group_id)
    if request.method == 'POST':
        group.delete()
        return redirect('groups')
    context = {
        'group': group,
    }
    return render(request, 'journal/group_delete_confirm.html', context)


def student_delete_view(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        messages.success(request, f"Студент '{student.last_name} {student.first_name}' успешно удален!")
        student.delete()
        return redirect('students')

    context = {
        'student': student
    }
    return render(request, 'journal/student_delete_confirm.html', context)


def grade_add_view(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = GradeForm()
    context = {
        'form': form,
        'page_title': 'Выставить новую оценку'
    }
    return render(request, 'journal/grade_form.html', context)


# ---- ГРУППЫ ----
class GroupListView(LoginRequiredMixin, ListView):
    model = Group
    template_name = 'journal/groups.html'
    context_object_name = 'groups_list'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('name')


class GroupDetailView(TeacherRequiredMixin, DetailView):
    model = Group
    template_name = 'journal/group_detail.html'
    context_object_name = 'group'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['student_count'] = Student.objects.filter(group=self.object).count()
        return context


class GroupCreateView(DeanRequiredMixin, CreateView):
    model = Group
    form_class = GroupForm
    template_name = 'journal/group_form.html'
    success_url = reverse_lazy('groups')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно создана!")
        return super().form_valid(form)


class GroupUpdateView(DeanRequiredMixin, UpdateView):
    model = Group
    form_class = GroupForm
    template_name = 'journal/group_form.html'
    success_url = reverse_lazy('groups')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно обновлена!")
        return super().form_valid(form)


class GroupDeleteView(DeanRequiredMixin, DeleteView):
    model = Group
    template_name = 'journal/group_delete_confirm.html'
    success_url = reverse_lazy('groups')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        messages.success(self.request, f"Группа '{self.object.name}' успешно удалена!")
        return super().post(request, *args, **kwargs)


# ---- СТУДЕНТЫ ----
class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'journal/students.html'
    context_object_name = 'students'

    def get_queryset(self):
        return super().get_queryset().order_by('user__last_name')


class StudentDetailView(StudentOrTeacherRequiredMixin, DetailView):
    model = Student
    template_name = 'journal/student_detail.html'
    context_object_name = 'student'
    pk_url_kwarg = 'student_id'

  

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.group:
            context['group_name'] = self.object.group.name
        else:
            context['group_name'] = 'Группа не назначена'
        return context


class StudentCreateView(DeanRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'journal/student_form.html'
    success_url = reverse_lazy('students')

    def form_valid(self, form):
        messages.success(
            self.request,
            f"Студент '{form.instance.last_name} {form.instance.first_name}' успешно добавлен!"
        )
        return super().form_valid(form)


class StudentUpdateView(DeanRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'journal/student_form.html'
    context_object_name = 'student'
    pk_url_kwarg = 'student_id'

    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(
            self.request,
            f"Студент '{form.instance.last_name} {form.instance.first_name}' успешно обновлен!"
        )
        return super().form_valid(form)


class StudentDeleteView(DeanRequiredMixin, DeleteView):
    model = Student
    template_name = 'journal/student_delete_confirm.html'
    context_object_name = 'student'
    pk_url_kwarg = 'student_id'
    success_url = reverse_lazy('students')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        messages.success(
            self.request,
            f"Студент '{self.object.last_name} {self.object.first_name}' успешно удален!"
        )
        return super().post(request, *args, **kwargs)


# ---- УЧИТЕЛЯ ----
class TeacherListView(LoginRequiredMixin, ListView):
    model = Teacher
    template_name = 'journal/teacher_list.html'
    context_object_name = 'teachers'

    def get_queryset(self):
        return super().get_queryset().order_by('user__last_name')


class TeacherDetailView(LoginRequiredMixin, DetailView):
    model = Teacher
    template_name = 'journal/teacher_detail.html'
    context_object_name = 'teacher'


class TeacherCreateView(DeanRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'journal/teacher_form.html'
    success_url = reverse_lazy('teachers')

    def form_valid(self, form):
        messages.success(self.request, f"Учитель {form.instance} успешно добавлен!")
        return super().form_valid(form)


class TeacherUpdateView(DeanRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'journal/teacher_form.html'
    success_url = reverse_lazy('teachers')

    def form_valid(self, form):
        messages.success(self.request, f"Данные учителя {form.instance} обновлены!")
        return super().form_valid(form)


class TeacherDeleteView(DeanRequiredMixin, DeleteView):
    model = Teacher
    template_name = 'journal/teacher_confirm_delete.html'
    success_url = reverse_lazy('teachers')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        messages.success(self.request, f"Учитель {self.object} удален!")
        return super().post(request, *args, **kwargs)


# ---- ПРЕДМЕТЫ ----
class SubjectListView(LoginRequiredMixin, ListView):
    model = Subject
    template_name = 'journal/subject_list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        return super().get_queryset().order_by('title')


class SubjectDetailView(LoginRequiredMixin, DetailView):
    model = Subject
    template_name = 'journal/subject_detail.html'
    context_object_name = 'subject'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teachers'] = self.object.teachers.all()
        return context


class SubjectCreateView(DeanRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'journal/subject_form.html'
    success_url = reverse_lazy('subjects')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно добавлен!")
        return super().form_valid(form)


class SubjectUpdateView(DeanRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'journal/subject_form.html'
    success_url = reverse_lazy('subjects')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно обновлен!")
        return super().form_valid(form)


class SubjectDeleteView(DeanRequiredMixin, DeleteView):
    model = Subject
    template_name = 'journal/subject_confirm_delete.html'
    success_url = reverse_lazy('subjects')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        messages.success(self.request, f"Предмет '{self.object.title}' успешно удален!")
        return super().post(request, *args, **kwargs)


# ---- РЕГИСТРАЦИЯ ----
class SignUpView(generic.CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


# ---- КАБИНЕТ ПРЕПОДАВАТЕЛЯ ----
class TeacherSubjectListView(TeacherRequiredMixin, ListView):
    template_name = 'journal/teacher_subject_list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        # self.request.user - это текущий залогиненный CustomUser
        # Через связь user->teacher получаем объект Teacher,
        # а затем через related_name `subjects` получаем все связанные предметы.
        try:
            teacher = self.request.user.teacher
            return teacher.subjects.all().order_by('title')
        except Teacher.DoesNotExist:
            return Subject.objects.none()

class GroupListViewForSubject(TeacherRequiredMixin, DetailView):
    model = Subject
    template_name = 'journal/group_list_for_subject.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'subject_id'  # Говорим DetailView, что ID брать из 'subject_id' в URL

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subject = self.get_object()
        context['groups'] = subject.groups.all().order_by('name')
        return context

class JournalView(TeacherRequiredMixin, View):
    template_name = 'journal/journal.html'

    def get(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        students = Student.objects.filter(group=group).order_by('user__last_name')

        journal_data = []
        for student in students:
            grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
            journal_data.append({
                'student': student,
                'grades': grades,
            })

        form = GradeForm(group=group)

        context = {
            'subject': subject,
            'group': group,
            'journal_data': journal_data,
            'form': form,
        }
        return render(request, self.template_name, context)

    def post(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)

        form = GradeForm(request.POST, group=group)

        if form.is_valid():
            grade = form.save(commit=False)
            grade.subject = subject
            grade.save()
            messages.success(request, f"Оценка '{grade.value}' для студента {grade.student} успешно добавлена!")
        else:
            students = Student.objects.filter(group=group).order_by('user__last_name')
            journal_data = []
            for student in students:
                grades = Grade.objects.filter(student=student, subject=subject).values_list('value', flat=True)
                journal_data.append({
                    'student': student,
                    'grades': list(grades),
                })

            context = {
                'subject': subject,
                'group': group,
                'journal_data': journal_data,
                'form': form,
            }
            messages.error(request, "Ошибка при добавлении оценки. Проверьте данные.")
            return render(request, self.template_name, context)

        return redirect('journal', subject_id=subject_id, group_id=group_id)

class GradeUpdateView(TeacherRequiredMixin, UpdateView):
    model = Grade
    fields = ['value']  # Позволяем редактировать только значение оценки
    template_name = 'journal/grade_form.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.group.id,
        })

    def form_valid(self, form):
        messages.success(self.request, "Оценка успешно обновлена.")
        return super().form_valid(form)


class GradeDeleteView(TeacherRequiredMixin, DeleteView):
    model = Grade
    template_name = 'journal/grade_confirm_delete.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.group.id,
        })

    def form_valid(self, form):
        messages.success(self.request, "Оценка успешно удалена.")
        return super().form_valid(form)

class StudentGradesView(StudentRequiredMixin, TemplateView):
    template_name = 'journal/student_grades.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        try:
            student = self.request.user.student
        except Student.DoesNotExist:
            student = None

        if student:
            grades = student.grades.select_related('subject').order_by('subject__title', '-date')

            grades_by_subject = OrderedDict()
            for grade in grades:
                subject_title = grade.subject.title
                if subject_title not in grades_by_subject:
                    grades_by_subject[subject_title] = []
                grades_by_subject[subject_title].append(grade)

            context['student'] = student
            context['grades_by_subject'] = grades_by_subject

        return context

@login_required
def login_redirect_view(request):
    user = request.user
    if user.is_superuser or user.role == CustomUser.Role.DEAN:
        return redirect('groups')  # или 'index'
    elif user.role == CustomUser.Role.TEACHER:
        return redirect('teacher_subjects')
    elif user.role == CustomUser.Role.STUDENT:
        return redirect('student_grades')
    elif user.role == CustomUser.Role.PARENT:
        return redirect('parent_dashboard')
    return redirect('index')

# ---- РОДИТЕЛИ (CRUD для Завуча) ----
class ParentListView(DeanRequiredMixin, ListView):
    model = Parent
    template_name = 'journal/parent_list.html'
    context_object_name = 'parents'

    def get_queryset(self):
        return super().get_queryset().select_related('user').order_by('user__last_name')


class ParentDetailView(DeanRequiredMixin, DetailView):
    model = Parent
    template_name = 'journal/parent_detail.html'
    context_object_name = 'parent'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['children'] = self.object.children.select_related('user', 'group').order_by('user__last_name')
        return context


class ParentCreateView(DeanRequiredMixin, CreateView):
    model = Parent
    form_class = ParentForm
    template_name = 'journal/parent_form.html'
    success_url = reverse_lazy('parents')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно добавлен!")
        return super().form_valid(form)


class ParentUpdateView(DeanRequiredMixin, UpdateView):
    model = Parent
    form_class = ParentForm
    template_name = 'journal/parent_form.html'
    success_url = reverse_lazy('parents')

    def form_valid(self, form):
        messages.success(self.request, f"Данные родителя '{form.instance}' обновлены!")
        return super().form_valid(form)


class ParentDeleteView(DeanRequiredMixin, DeleteView):
    model = Parent
    template_name = 'journal/parent_confirm_delete.html'
    success_url = reverse_lazy('parents')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        messages.success(self.request, f"Родитель '{self.object}' удален!")
        return super().post(request, *args, **kwargs)

class ParentDashboardView(ParentRequiredMixin, TemplateView):
    template_name = 'journal/parent_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        try:
            parent = self.request.user.parent
        except Parent.DoesNotExist:
            parent = None

        children_data = []
        if parent:
            children = parent.children.select_related('user', 'group').order_by('user__last_name')
            for child in children:
                grades = child.grades.select_related('subject').order_by('subject__title', '-date')
                grades_by_subject = OrderedDict()
                for grade in grades:
                    subject_title = grade.subject.title
                    if subject_title not in grades_by_subject:
                        grades_by_subject[subject_title] = []
                    grades_by_subject[subject_title].append(grade)

                children_data.append({
                    'student': child,
                    'grades_by_subject': grades_by_subject,
                })

        context['parent'] = parent
        context['children_data'] = children_data
        return context