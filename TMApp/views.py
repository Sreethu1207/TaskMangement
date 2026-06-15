from django.contrib.auth import authenticate, login, logout
from django.core.checks import messages
from django.core.paginator import Paginator
from django.shortcuts import render, redirect

from TMApp.forms import LoginRegistration, UserForm, TaskForm
from TMApp.filters import TaskFilter
from TMApp.models import Task


# Create your views here.
def index(request):
    return render(request, 'index.html')


def UserRegistration(request):
    login_form = LoginRegistration()
    user_form = UserForm()
    if request.method == 'POST':
        login_form = LoginRegistration(request.POST)
        user_form = UserForm(request.POST)
        if login_form.is_valid() and user_form.is_valid():
            user = login_form.save(commit=False)
            user.is_user = True
            user.save()
            c = user_form.save(commit=False)
            c.user = user
            c.save()
            return redirect('login_view')
    return render(request, 'user_registration.html', {'login_form': login_form, 'user_form': user_form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('uname')
        password = request.POST.get('pass')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            elif user.is_user:
                return redirect('user_dashboard')
        else:
            messages.info(request, 'invalid credentials')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login_view')


def user_dashboard(request):
    return render(request, 'user/user_dashboard.html')


def admin_dashboard(request):
    return render(request, 'admin/admin_dashboard.html')


def create_task(request):
    form = TaskForm()
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('view_task')

    return render(request, 'user/create_task.html', {'form': form})


def view_task(request):
    data = Task.objects.filter(user=request.user)
    taskFilter = TaskFilter(request.GET, queryset=data)
    data = taskFilter.qs
    paginator = Paginator(data, 2)  # Show 25 contacts per page.

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'data': data,
        'taskFilter': taskFilter,
        'page_obj':page_obj
    }
    return render(request, 'user/view_task.html',context)


def view_details(request, id):
    data = Task.objects.get(id=id)
    return render(request, 'user/view_details.html', {'data': data})


def update_task(request, id):
    data = Task.objects.get(id=id)
    form = TaskForm(instance=data)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('view_task')

    return render(request, 'user/update_task.html', {'form': form})


def delete_task(request, id):
    data = Task.objects.get(id=id)
    data.delete()
    return redirect('view_task')


def update_status(request, id):
    data = Task.objects.get(id=id)
    data.completed = True
    data.save()
    return redirect('view_task')


def admin_view_task(request):
    data=Task.objects.all()
    return render(request, 'admin/admin_view_task.html', {'data': data})

