from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Profile, OrderRequest
from .forms import RegisterForm, LoginForm, OrderRequestForm


def home(request):
    return render(request, 'home.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = RegisterForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data['username']

            if User.objects.filter(username=username).exists():
                messages.error(request, 'Пользователь с таким логином уже существует.')
                return render(request, 'register.html', {'form': form})

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )

            Profile.objects.create(
                user=user,
                full_name=form.cleaned_data['full_name'],
                phone=form.cleaned_data['phone'],
                email=form.cleaned_data['email']
            )

            messages.success(request, 'Регистрация прошла успешно. Теперь войдите в аккаунт.')
            return redirect('login')
        else:
            messages.error(request, 'Ошибка регистрации. Проверьте введённые данные.')

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request, data=request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Вы успешно вошли в систему.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Неверный логин или пароль.')

    return render(request, 'login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'Вы вышли из аккаунта.')
    return redirect('home')


@login_required
def dashboard(request):
    orders = OrderRequest.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'orders': orders})


@login_required
def request_create(request):
    form = OrderRequestForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()

            messages.success(request, 'Заявка успешно создана.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Ошибка при создании заявки.')

    return render(request, 'request_create.html', {'form': form})


@login_required
def request_list(request):
    orders = OrderRequest.objects.filter(user=request.user)
    return render(request, 'request_list.html', {'orders': orders})


@login_required
def request_detail(request, pk):
    order = get_object_or_404(OrderRequest, pk=pk, user=request.user)
    return render(request, 'request_detail.html', {'order': order})