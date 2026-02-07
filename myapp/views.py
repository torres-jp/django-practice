from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404

from .models import Project, Task
from .forms import CreateTask, CreateNewProject
# Create your views here.


def index(request):
    title = "Django course!!"
    return render(request, "index.html", {"title": title})


def hello(request, username):
    print(username)
    return HttpResponse("<h1>Hello, %s!</h1>" % username)


def about(request):
    username = "Pedro"
    return render(request, "about.html", {"username": username})


def projects(request):
    # projects = list(Project.objects.values())
    projects = Project.objects.all()
    return render(request, "projects/projects.html", {"projects": projects})


def tasks(request):
    # task = Task.objects.get(title=title)
    tasks = Task.objects.all()
    return render(request, "tasks/tasks.html", {"tasks": tasks})


def create_task(request):
    if request.method == "GET":
        # show interface
        return render(request, "tasks/create_task.html", {"form": CreateTask()})
    else:
        Task.objects.create(
            title=request.POST["title"],
            description=request.POST["description"],
            project_id=2,
        )
        return redirect("tasks")


def create_project(request):
    if request.method == "GET":
        return render(
            request, "projects/create_project.html", {"form": CreateNewProject()}
        )
    else:
        Project.objects.create(name=request.POST["name"])
        return redirect("projects")


def Project_Detail(request, id):
    project = get_object_or_404(Project, id=id)
    tasks = Task.objects.filter(project_id=id)
    return render(request, "projects/detail.html", {"project": project, "tasks": tasks})
