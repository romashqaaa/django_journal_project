# journal/mixins.py
from django.contrib.auth.mixins import AccessMixin
# Импортируем нашу кастомную модель, чтобы получить доступ к ролям
from users.models import CustomUser


class TeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является преподавателем,
    завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        # Сначала проверяем, аутентифицирован ли пользователь
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        # Проверяем, является ли пользователь суперюзером
        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        # Проверяем, входит ли роль пользователя в разрешенный список
        allowed_roles = [
            CustomUser.Role.TEACHER,
            CustomUser.Role.DEAN,
        ]
        if request.user.role not in allowed_roles:
            # Если роль не подходит, вызываем стандартный обработчик "нет доступа"
            return self.handle_no_permission()

        # Если все проверки пройдены, продолжаем стандартную обработку запроса
        return super().dispatch(request, *args, **kwargs)


class DeanRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является завучем
    или администратором (суперпользователем).
    """
    def dispatch(self, request, *args, **kwargs):
        # Сначала проверяем, аутентифицирован ли пользователь
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        # Проверяем, является ли пользователь суперюзером
        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        # Проверяем, является ли пользователь завучем
        if request.user.role != CustomUser.Role.DEAN:
            # Если роль не подходит, вызываем стандартный обработчик "нет доступа"
            return self.handle_no_permission()

        # Если все проверки пройдены, продолжаем стандартную обработку запроса
        return super().dispatch(request, *args, **kwargs)

class StudentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является студентом.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        # Проверяем, что роль пользователя - Студент
        if request.user.role != CustomUser.Role.STUDENT:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)

class StudentOrTeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь:
    1. Является преподавателем/завучем (или суперпользователем).
    2. ИЛИ является студентом, который просматривает СВОЮ страницу.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        # Если это преподаватель, завуч или админ — разрешаем доступ
        allowed_roles = [CustomUser.Role.TEACHER, CustomUser.Role.DEAN]
        if request.user.role in allowed_roles or request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        # Если это студент — проверяем, его ли это страница
        if request.user.role == CustomUser.Role.STUDENT:
            student_id = self.kwargs.get('student_id')
            if student_id == request.user.id:
                return super().dispatch(request, *args, **kwargs)
        # Если это родитель — проверяем, привязан ли к нему этот студент
        if request.user.role == CustomUser.Role.PARENT:
            student_id = self.kwargs.get('student_id')
            if hasattr(request.user, 'parent') and request.user.parent.children.filter(pk=student_id).exists():
                return super().dispatch(request, *args, **kwargs)
        return self.handle_no_permission()

class ParentRequiredMixin(AccessMixin):
    """
    Миксин, который дает доступ только пользователям с ролью Родитель.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.role != CustomUser.Role.PARENT:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)