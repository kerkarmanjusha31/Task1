from django.shortcuts import render
from .forms import StudentForm
# Create your views here.
def stud_view(request):
    form=StudentForm()
    return render(request,'stud.html',{'form1':form})