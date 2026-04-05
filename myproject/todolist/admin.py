from django.contrib import admin
from todolist.models import TodoList,Post

# Register your models here.
admin.site.register(TodoList)
admin.site.register(Post)