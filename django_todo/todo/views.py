from django.shortcuts import get_object_or_404, redirect, render
from .models import Task
from .forms import AddTask

def _task_context(view_name):
    return {
        'task_list': Task.objects.order_by('due_date'),
        'view_name': view_name,
    }

def index(request):
    context = _task_context('index')
    return render(request, 'todo/index.html', context)

def completed(request):
    context = _task_context('completed')
    return render(request, 'todo/completed.html', context)

def all(request):
    context = _task_context('all')
    return render(request, 'todo/all.html', context)

def toggle_complete(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.complete = not task.complete
    task.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def add_task(request):
    if request.method == 'POST':
        form = AddTask(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AddTask()

    return render(request, 'todo/add.html', {'form': form})

def edit_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    if request.method == 'POST':
        form = AddTask(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AddTask(instance=task)

    context = {
        "form": form,
        "task": task,
    }
    return render(request, "todo/edit.html", context)
