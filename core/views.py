from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from core.forms import TaskForm
from core.models import Task
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request,'core/home.html')

@login_required(login_url='users:login')
def change_task_status(request,taskid):
    task = get_object_or_404(Task,id=taskid,user=request.user)
    if task.status == "Not Done":
        task.status = "Done"
    else:
        task.status = "Not Done"
    task.save()
    return redirect('core:tasks')

@login_required(login_url='users:login')
def tasks_list(request):
    user = request.user
    tasks = Task.objects.filter(user=user)
    context = {
        "tasks":tasks,
        "user":user
    }
    return render(request,'core/tasks.html',context)

@login_required(login_url='users:login')
def create_task(request):
    error_message = None
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request,"Task added successfully!",)
            return redirect('core:tasks')
        else:
            error_message = "Invalid Form Inputs"
    else:
        form = TaskForm()
    return render(request,'core/create_task.html',{
        'form':form,
        'error_message':error_message
    })

@login_required(login_url='users:login')
def edit_task(request,taskid):
    task = get_object_or_404(Task , id=taskid,user = request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST,instance=task)
        if form.is_valid():
            form.save()
            messages.success(request,"Task updated successfully!",)
            return redirect('core:tasks')
    else:
        form = TaskForm(instance=task)
        return render(request,'core/edit_task.html',{
            'task':task,
            'form':form
        })
    
@login_required(login_url='users:login')
def delete_task(request,taskid):
    task = get_object_or_404(Task,id = taskid)
    task.delete()
    messages.success(request,"Task deleted successfully!",)
    return redirect('core:tasks')

