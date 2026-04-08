from django.shortcuts import render
from rest_framework import viewsets

from .models import Todo
from .seriallizers import TodoSerializer
# Create your views here.
class TodoView(viewsets.ModelViewSet):
    queryset = Todo.objects.all().order_by('-created_at')
    serializer_class = TodoSerializer