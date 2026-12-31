from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def index(request):
    tasks = Task.objects.all()

    total = Task.objects.count()
    pending = Task.objects.filter(status='Pending').count()
    completed = Task.objects.filter(status='Completed').count()

    return render(request, 'index.html', {
        'tasks': tasks,
        'total': total,
        'pending': pending,
        'completed': completed,
    })


def add_task(request):
    task_id = request.POST.get('id') or request.GET.get('id')
    task = get_object_or_404(Task, id=task_id) if task_id else None

    if request.method == 'POST':
        if 'delete' in request.POST and task:
            task.delete()
            return redirect('home')

        if 'update' in request.POST and task:
            form = TaskForm(request.POST, instance=task)
            if form.is_valid():
                form.save()
                return redirect('home')
        else:
            form = TaskForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('home')
    else:
        form = TaskForm(instance=task) if task else TaskForm()

    return render(request, 'add_task.html', {
        'form': form,
        'id': task.id if task else '',
    })


def update_task(request):
    if request.method == 'POST':
        task_id = request.POST.get('id')
        task = get_object_or_404(Task, id=task_id)

        if 'edit' in request.POST:
            form = TaskForm(instance=task)
            return render(request, 'update_task.html', {
                'form': form,
                'id': task.id,
            })

        if 'update' in request.POST:
            form = TaskForm(request.POST, instance=task)
            if form.is_valid():
                form.save()
                return redirect('home')
            return render(request, 'update_task.html', {
                'form': form,
                'id': task.id,
            })

    return redirect('home')


def delete_task(request):
    if request.method == 'POST':
        task_id = request.POST.get('id')
        task = get_object_or_404(Task, id=task_id)
        task.delete()

    return redirect('home')

def complete_task(request):
    if request.method == 'POST':
        task_id = request.POST.get('id')
        task = get_object_or_404(Task, id=task_id)
        action = request.POST.get('action')

        if action == 'complete':
            task.status = 'Completed'
            task.save()
        elif action == 'pending':
            task.status = 'Pending'
            task.save()

    return redirect('home')



def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')
