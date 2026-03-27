from django.shortcuts import render, redirect , get_object_or_404
from django.urls import reverse
from .models import Task

def task_list(request):
    task = Task.objects.all().order_by('-created_at')
    return render(request , 'task_list.html',{'tasks':task})

def task_created(request):
    if request.method =='POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Task.objects.create(title = title, description = description)
            return redirect (reverse('todo:task_list'))      
        error = "Title cannot be empty."  
        return render (request , 'task_form.html', {'error':error})
    return render (request, 'task_form.html')
    
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()

        if title:
            task.title = title
            task.description = description

            # 🔥 MAIN FIX
            task.completed = 'completed' in request.POST

            task.save()
            return redirect('todo:task_list')

        return render(request, 'task_form.html', {
            'task': task,
            'error': "Title cannot be empty."
        })

    return render(request, 'task_form.html', {'task': task})
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()

        if title:
            task.title = title
            task.description = description

            # ✅ MAIN FIX
            task.completed = 'completed' in request.POST

            task.save()
            return redirect('todo:task_list')

        return render(request, 'task_form.html', {
            'task': task,
            'error': "Title cannot be empty."
        })

    return render(request, 'task_form.html', {'task': task})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        return redirect(reverse('todo:task_list'))

    return render(request, 'task_confirm_delete.html', {'task': task})

def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect(reverse('todo:task_list'))