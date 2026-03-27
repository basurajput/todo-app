from django.contrib import admin
from .models import Task


@admin.register(Task)
class taskadmin(admin.ModelAdmin):
    list_display = ['id','name','description','completed','created_at','updated_at']
    search_fields = ['name','completed', 'description']
    ordering = ['-created_at']
