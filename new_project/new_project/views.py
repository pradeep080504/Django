from django.http import HttpResponse,JsonResponse
from django.shortcuts import render
from api .models import Task

def home(request):
    tasks = Task.objects.filter(completed = False).order_by("-update_at")
    comp_task = Task.objects.filter(completed=True)
    return render(request,"home.html",{"tasks":tasks,"comp_task":comp_task},)