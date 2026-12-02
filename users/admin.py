# users/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    # Добавляем поле 'role' в отображение в списке и в формы
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'role')

    # Копируем fieldsets из родительского класса и добавляем свое поле
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительные поля', {'fields': ('role',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('role',)}),
    )

admin.site.register(CustomUser, CustomUserAdmin)