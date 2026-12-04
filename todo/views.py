from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import Task


def task_list(request: HttpRequest) -> HttpResponse:

    tasks = Task.objects.all().order_by("-created_at")
    return render(request, "todo/list.html", {"tasks": tasks})


def task_detail(request: HttpRequest, id: int) -> HttpResponse:
    task = get_object_or_404(Task, id=id)
    return render(request, "todo/detail.html", {"task": task})


def task_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        if title:
            Task.objects.create(title=title, description=description)
            return redirect("task_list")
    return render(request, "todo/create.html")


def task_toggle(request: HttpRequest, id: int) -> HttpResponse:
    task = get_object_or_404(Task, id=id)
    task.is_completed = not task.is_completed
    task.save()

    next_url = request.GET.get("next", "task_list")
    if next_url == "detail":
        return redirect("task_detail", id=task.id)
    return redirect("task_list")
