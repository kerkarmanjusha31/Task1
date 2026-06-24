from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    rollno=models.IntegerField()
    semester=models.IntegerField()
    email=models.EmailField(unique=True)
    department=models.CharField(max_length=50)
    percentage=models.FloatField()
    phone=models.IntegerField( )

    def __str__(self):
        return self.name