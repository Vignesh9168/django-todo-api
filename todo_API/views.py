from django.shortcuts import render

from rest_framework.viewsets import  ModelViewSet
from .models import todo_table
from .serializers import todo_serializer

# Create your views here.


class TodoList(ModelViewSet):
    queryset = todo_table.objects.all().order_by('created_date')
    serializer_class = todo_serializer

