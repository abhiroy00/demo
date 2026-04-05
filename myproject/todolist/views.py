from django.shortcuts import render
from todolist.models import TodoList

# Create your views here.

from django.db.models import Q

def todolist(request):
    todos = TodoList.objects.all()
    query = request.GET.get('q')

    if query:
        todos = TodoList.objects.filter(
            Q(content__istartswith=query) |   # starts with
            Q(content__icontains=query)   |
            Q(content__iendswith=query)
        )

    if request.method == "POST":
        content = request.POST.get("content")
        TodoList.objects.create(content=content)

    return render(request, 'todo.html', {"todos": todos})