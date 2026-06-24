from django.shortcuts import render, redirect
from .forms import EmployeeForm

def employee_register(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            print("Saved Successfully")
            return redirect('employee_register')
        else:
            print(form.errors)

    else:
        form = EmployeeForm()

    return render(request, 'employee_register.html', {'form': form})