from django.shortcuts import render
from .models import  Student
from .serializer import Stu_Serializer
from rest_framework import status, viewsets


class UserViewSet(viewsets.ModelViewSet): 
    queryset = Student.objects.all()
    serializer_class = Stu_Serializer
    