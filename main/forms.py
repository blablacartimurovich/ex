from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import OrderRequest


class RegisterForm(forms.Form):
    username = forms.CharField(
        label='Логин',
        widget=forms.TextInput(attrs={'placeholder': 'Введите логин'})
    )
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль'})
    )
    full_name = forms.CharField(
        label='ФИО',
        widget=forms.TextInput(attrs={'placeholder': 'Иванов Иван Иванович'})
    )
    phone = forms.CharField(
        label='Телефон',
        widget=forms.TextInput(attrs={'placeholder': '+7 900 000-00-00'})
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'placeholder': 'mail@example.com'})
    )


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Логин',
        widget=forms.TextInput(attrs={'placeholder': 'Введите логин'})
    )
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль'})
    )


class OrderRequestForm(forms.ModelForm):
    class Meta:
        model = OrderRequest
        fields = ['title', 'category', 'description', 'event_date', 'payment_method']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Введите название заявки'}),
            'category': forms.Select(choices=[
                ('', 'Выберите категорию'),
                ('Помещение', 'Помещение'),
                ('Конференция', 'Конференция'),
                ('Коворкинг', 'Коворкинг'),
                ('Услуга', 'Услуга'),
            ]),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Введите описание'}),
            'event_date': forms.DateInput(attrs={'type': 'date'}),
        }