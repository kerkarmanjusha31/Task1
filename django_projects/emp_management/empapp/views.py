from django.shortcuts import render
from django.http import HttpResponse
from empapp.models import Employee,Role,Department
from django.db.models import Q
import datetime
# Create your views here.
def index(request):
    return render(request,"index.html")


def all_emp(request):
    emp=Employee.objects.all()
    context={
        'emps':emp
    }
    return render(request,"all_emp.html",context)

def add_emp(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        dept = request.POST.get('dept')
        salary = request.POST.get('salary')
        role = request.POST.get('role')
        phone = request.POST.get('phone')
        bonus = request.POST.get('bonus')

        if not dept or not role:
            return HttpResponse("Please select Department and Role.")

        new_emp = Employee(
            first_name=first_name,
            last_name=last_name,
            dept_id=int(dept),
            salary=salary,
            bonus=bonus,
            role_id=int(role),
            phone=phone,
            hire_date=datetime.datetime.now()
        )

        new_emp.save()

        return HttpResponse("Employee Added Successfully!")

    return render(request, "add_emp.html")
    

def remove_emp(request,emp1_id = 0):
    if emp1_id:
        try:
            emp_to_be_removed=Employee.objects.get(id=emp1_id)
            emp_to_be_removed.delete()
            return HttpResponse("Employee removed successfully")
        except:
            return HttpResponse("please Enter A valid  EMP ID")
        
    emp=Employee.objects.all()
    context={
        'emps':emp
    }
    return render(request,"remove_emp.html",context)

def filter_emp(request):
    if request.method =='POST':
        name=request.POST['name']
        dept=request.POST['dept']
        role=request.POST['role']
        emps=Employee.objects.all()

        if name:
            emps=emps.filter(Q(first_name__icontains=name)|Q(last_name__icontains=name))
        if dept:
            emps=emps.filter(dept__name__icontains=dept)
        if role:
            emps=emps.filter(role__name__icontains=role)
        context={
            'emps':emps
        }
    
        return render(request,"all_emp.html",context)
    
    elif request.method=='GET':
        return render(request,"filter_emp.html")
    else:
        return HttpResponse("An exception Occurred!")