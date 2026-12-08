
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q

from .forms import TaskForm
from .models import Task


def dashboard(request):

    tasks = Task.objects.all().order_by('-created_at')

    total_tasks = tasks.count()
    pending_tasks = tasks.filter(is_completed=False).count()
    completed_tasks = tasks.filter(is_completed=True).count()

    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,
        'completed_tasks': completed_tasks
    }

    return render(request, 'tasks/dashboard.html', context)


def add_task(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            Task.objects.create(
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description'],
                due_date=form.cleaned_data['due_date']
            )

            messages.success(request, "Task created successfully!")

            return redirect('dashboard')

    else:
        form = TaskForm()

    return render(request, 'tasks/add_task.html', {'form': form})


def complete_task(request, task_id):

    if request.method == 'POST':

        task = get_object_or_404(Task, id=task_id)

        task.is_completed = True
        task.save()

        messages.success(request, "Task completed successfully!")

    return redirect('dashboard')


def all_tasks(request):

    tasks = Task.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')

    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    if status_filter == 'pending':
        tasks = tasks.filter(is_completed=False)

    elif status_filter == 'completed':
        tasks = tasks.filter(is_completed=True)

    context = {
        'tasks': tasks,
        'search_query': search_query,
        'status_filter': status_filter
    }

    return render(request, 'tasks/all_task.html', context)


def edit_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task.title = form.cleaned_data['title']
            task.description = form.cleaned_data['description']
            task.due_date = form.cleaned_data['due_date']

            task.save()

            messages.success(request, "Task updated successfully!")

            return redirect('all_tasks')

    else:

        form = TaskForm(initial={
            'title': task.title,
            'description': task.description,
            'due_date': task.due_date
        })

    return render(
        request,
        'tasks/edit_task.html',
        {'form': form, 'task': task}
    )


def delete_task(request, task_id):

    if request.method == 'POST':

        task = get_object_or_404(Task, id=task_id)
        task.delete()

        messages.success(request, "Task deleted successfully!")

    return redirect('all_tasks')
