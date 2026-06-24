from django.shortcuts import render, redirect
from .forms import StudentForm

def student_register(request):

    print("VIEW CALLED")

    if request.method == "POST":
        print("POST RECEIVED")

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            print("DATA SAVED")
            return redirect('student_register')

        else:
            print("FORM ERRORS:")
            print(form.errors)

    else:
        form = StudentForm()

    return render(request, 'student_register.html', {'form': form})