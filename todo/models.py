from django.db import models

class Task(models.Model):
    name = models.CharField(max_length=40)
    title = models.CharField(max_length=100, default="New Task")
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
