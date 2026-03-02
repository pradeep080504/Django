from django.shortcuts import get_object_or_404, redirect, render
from .models import Task
from django.http import HttpResponse


# Create your views here.
def task(request):
    Task.objects.create(task=request.POST.get("task"))
    return redirect("home")

def mark(request,pk):
    task = Task.objects.get(pk=pk)
    task.completed= True
    task.save()
    return redirect("home")

def mark_delete(request,pk):
    task = get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect("home")

def mark_undone(request,pk):
    task = get_object_or_404(Task,pk=pk)
    task.completed = False
    task.save()
    return redirect("home")

def mark_edit(request,pk):
    tasks = get_object_or_404(Task,pk=pk)
    if request.method == "POST":
        new_task=request.POST["task"]
        tasks.task = new_task
        tasks.save()
        return redirect("home")
    else:
        context={
        "tasks":tasks
        }
        return render(request,"edit.html",context)