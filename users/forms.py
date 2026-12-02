from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

# Это автоматически подтянет ваш CustomUser
User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        # Добавляем поле role к стандартным полям (username, пароли)
        fields = UserCreationForm.Meta.fields + ('role',)