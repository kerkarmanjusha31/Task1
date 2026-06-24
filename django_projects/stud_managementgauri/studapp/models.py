from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    roll_no = models.IntegerField(unique=True)

    department = models.ForeignKey(Department,on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    phone = models.CharField(max_length=10)

    email = models.EmailField(unique=True)

    address = models.TextField()

    admission_date = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"