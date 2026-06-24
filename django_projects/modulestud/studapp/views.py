from django.shortcuts import render
from studapp.models import Student

# Create your views here.
def employee(request):
    stud = Student.objects.all()
    return render(request,'student.html',{'students': stud})
