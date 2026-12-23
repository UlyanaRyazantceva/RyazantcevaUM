from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import User, Application
from .forms import RegisterForm, LoginForm, AppForm

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Успешная регистрация!')
        return redirect('login')
    return render(request, 'register.html', {'form': form})

def logout(request):
    form = LoginForm(request.POST or None)
    if form.is_valid():
        user = User.objects.filter(login=form.cleaned_data['login'], password=form.cleaned_data['password']).first()
        if user:
            request.session['user_id'] = user.id
            request.session['role'] = user.role
            return redirect('adminPanel' if user.role == 'admin' else 'apps')
        messages.error(request, 'Неверный логин или пароль')
    return render(request, 'login.html', {'form': form})

def appa(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    apps = Application.objects.filter(user_id=user_id).order_by('-id')
    return render(request, 'apps.html', {'apps': apps})

def createApps(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    form = AppForm(request.POST or None)
    if form.is_valid():
        app = form.save(commit=False)
        app.user_id = user_id
        app.save()
        return redirect('apps')
    return render(request, 'createAppsr.html', {'form': form})

def adminPanel(request):
    if request.session.get('role') != 'admin':
        return redirect('login')
    if request.method == 'POST':
        app = get_object_or_404(Application, id=request.POST.get('application_id'))
        app.status = request.POST.get('status')
        app.save()
        return redirect('adminPanel')
    return render(request, 'adminPanel.html', {'apps': Application.objects.all().order_by('-id')})

def logout(request):
    request.session.flush()
    return redirect('login')