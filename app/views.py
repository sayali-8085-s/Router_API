from django.shortcuts import render
from .serializers import StudentSerializer
from .models import Student

# Create your views here.
from rest_framework import viewsets

# model view set
class userviewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing accounts.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
