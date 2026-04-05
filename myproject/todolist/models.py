from django.db import models

# Create your models here.

class TodoList(models.Model):
    content=models.CharField()
    created_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.content}"
    
class Post(models.Model):
    title = models.CharField(max_length=128)
    # Images will be saved to the 'media/images/' folder
    cover = models.ImageField(upload_to='images/') 

    def __str__(self):
        return self.title