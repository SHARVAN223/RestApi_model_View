from django.db import models

class Student(models.Model):
    Name = models.CharField(max_length=50)
    Email= models.EmailField()
    Age=models.IntegerField()
    Contact = models.IntegerField()
    