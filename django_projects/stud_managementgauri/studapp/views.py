from django.shortcuts import render
from django.http import HttpResponse
from .models import Student, Department, Course
from django.db.models import Q


def index(request):
    return render(request, "index.html")


def all_student(request):
    students = Student.objects.all()

    context = {
        'students': students
    }

    return render(request, "all_student.html", context)


def add_student(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        roll_no = request.POST.get('roll_no')
        department = request.POST.get('department')
        course = request.POST.get('course')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        admission_date = request.POST.get('admission_date')

        new_student = Student(
            first_name=first_name,
            last_name=last_name,
            roll_no=roll_no,
            department_id=int(department),
            course_id=int(course),
            phone=phone,
            email=email,
            address=address,
            admission_date=admission_date
        )

        new_student.save()

        return HttpResponse("Student Added Successfully!")

    context = {
        'departments': Department.objects.all(),
        'courses': Course.objects.all()
    }

    return render(request, "add_student.html", context)


def remove_student(request, student_id=0):

    if student_id:

        try:
            student = Student.objects.get(id=student_id)
            student.delete()

            return HttpResponse("Student Removed Successfully!")

        except:
            return HttpResponse("Please Enter Valid Student ID")

    students = Student.objects.all()

    context = {
        'students': students
    }

    return render(request, "remove_student.html", context)


def filter_student(request):

    if request.method == 'POST':

        name = request.POST['name']
        department = request.POST['department']
        course = request.POST['course']

        students = Student.objects.all()

        if name:
            students = students.filter(
                Q(first_name__icontains=name) |
                Q(last_name__icontains=name)
            )

        if department:
            students = students.filter(
                department__name__icontains=department
            )

        if course:
            students = students.filter(
                course__name__icontains=course
            )

        context = {
            'students': students
        }

        return render(request, "all_student.html", context)

    elif request.method == 'GET':
        return render(request, "filter_student.html")

    else:
        return HttpResponse("An Exception Occurred!")