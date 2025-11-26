"""task_analyzer URL Configuration

The `urlpatterns` list routes URLs to views. It contains the admin
route and the API route for the `tasks` app.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/tasks/', include('tasks.urls')),
]
