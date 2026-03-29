from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import User
from .forms import LoginForm, RegisterForm

def index(request):
    return render(request, 'index.html')

def view_user(request, user_slug):
    user = get_object_or_404(User, user_slug=user_slug)

    return render(request, 'user/view.html', {'user': user})

def register_user(request):
    if request.user.is_authenticated:
        messages.warning(request, 'Регистрация на сайте недоступна для уже авторизованных пользователей')
        return redirect('/')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            new_user = form.save(commit=False)
            new_user.set_password(form.cleaned_data['password'])
            new_user.save()
            login(request, new_user)
            messages.success(request, 'Регистрация успешна! Добро пожаловать.')
        else:
            messages.error(request, 'Ошибка заполнения формы: ' + str(form.errors.as_text()))

        return redirect('/')

    else:
        form = RegisterForm()
    return render(request, 'user/register.html', {'userform': form})

def login_user(request):
    if request.user.is_authenticated:
        messages.warning(request, 'Вы уже вошли на сайт')
        return redirect('/')
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username=cd['username'], password=cd['password'])
            if user is not None:
                if user.is_active:
                    login(request, user)
                    messages.success(request, 'Вы вошли на сайт')
                else:
                    messages.warning(request, 'Учётная запись неактивна')
            else:
                messages.error(request, 'Неправильное имя или пароль пользователя')
        else:
            messages.error(request, 'Вы не заполнили все необходимые поля')

        return redirect('/')
    else:
        form = LoginForm()
    return render(request, 'user/login.html', {'form': form})

def logout_user(request):
    if not request.user.is_authenticated:
        messages.warning(request, 'Вы не авторизованы')
        return redirect('/')
    logout(request)
    messages.info(request, 'Вы успешно вышли')

    return redirect('/')

def reset_password(request):

    return render(request, 'user/register.html')
