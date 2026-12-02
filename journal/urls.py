from django.urls import path, include
from . import views
from django.contrib import admin

urlpatterns = [
    path('my-grades/', views.StudentGradesView.as_view(), name='student_grades'),
    path('', views.index_view, name='index'),
    # ... остальные маршруты ...

    # ---- ОСНОВНЫЕ СТРАНИЦЫ ----
    path('', views.index_view, name='index'),
    path('contacts/', views.contacts_view, name='contacts'),
    path('about/', views.about_view, name='about'),

    # ---- СТУДЕНТЫ ----
    path('students/', views.StudentListView.as_view(), name='students'),
    path('student/add/', views.StudentCreateView.as_view(), name='student_add'),
    path('student/<int:student_id>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('student/<int:student_id>/edit/', views.StudentUpdateView.as_view(), name='student_edit'),
    path('student/<int:student_id>/delete/', views.StudentDeleteView.as_view(), name='student_delete'),

    # ---- ОЦЕНКИ ----
    path('grade/add/', views.grade_add_view, name='grade_add'),

    # ---- ГРУППЫ ----
    path('groups/', views.GroupListView.as_view(), name='groups'),
    path('groups/add/', views.GroupCreateView.as_view(), name='group_add'),
    path('groups/<int:pk>/', views.GroupDetailView.as_view(), name='group_detail'),
    path('groups/<int:pk>/edit/', views.GroupUpdateView.as_view(), name='group_edit'),
    path('groups/<int:pk>/delete/', views.GroupDeleteView.as_view(), name='group_delete'),

    # ---- УЧИТЕЛЯ ----
    path('teachers/', views.TeacherListView.as_view(), name='teachers'),
    path('teacher/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher_detail'),
    path('teacher/add/', views.TeacherCreateView.as_view(), name='teacher_add'),
    path('teacher/<int:pk>/edit/', views.TeacherUpdateView.as_view(), name='teacher_edit'),
    path('teacher/<int:pk>/delete/', views.TeacherDeleteView.as_view(), name='teacher_delete'),

    # ---- КАБИНЕТ ПРЕПОДАВАТЕЛЯ ----
    path('my-subjects/', views.TeacherSubjectListView.as_view(), name='teacher_subjects'),
    path('subject/<int:subject_id>/groups/', views.GroupListViewForSubject.as_view(), name='groups_for_subject'),
    path('subject/<int:subject_id>/groups/', views.GroupListViewForSubject.as_view(), name='groups_for_subject'),
    path('subject/<int:subject_id>/group/<int:group_id>/journal/', views.JournalView.as_view(), name='journal'),
    path('subject/<int:subject_id>/group/<int:group_id>/journal/', views.JournalView.as_view(), name='journal'),
    path('grade/<int:grade_id>/edit/', views.GradeUpdateView.as_view(), name='grade_edit'),
    path('grade/<int:grade_id>/delete/', views.GradeDeleteView.as_view(), name='grade_delete'),
    


    # ---- ПРЕДМЕТЫ ----
    path('subjects/', views.SubjectListView.as_view(), name='subjects'),
    path('subject/<int:pk>/', views.SubjectDetailView.as_view(), name='subject_detail'),
    path('subject/add/', views.SubjectCreateView.as_view(), name='subject_add'),
    path('subject/<int:pk>/edit/', views.SubjectUpdateView.as_view(), name='subject_edit'),
    path('subject/<int:pk>/delete/', views.SubjectDeleteView.as_view(), name='subject_delete'),

    # ---- АДМИНКА И АВТОРИЗАЦИЯ ----
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('signup/', views.SignUpView.as_view(), name='signup'),

    path('login-redirect/', views.login_redirect_view, name='login_redirect'),

    # ---- РОДИТЕЛИ ----
    path('parent-dashboard/', views.ParentDashboardView.as_view(), name='parent_dashboard'),
    path('parents/', views.ParentListView.as_view(), name='parents'),
    path('parent/add/', views.ParentCreateView.as_view(), name='parent_add'),
    path('parent/<int:pk>/', views.ParentDetailView.as_view(), name='parent_detail'),
    path('parent/<int:pk>/edit/', views.ParentUpdateView.as_view(), name='parent_edit'),
    path('parent/<int:pk>/delete/', views.ParentDeleteView.as_view(), name='parent_delete'),
]
