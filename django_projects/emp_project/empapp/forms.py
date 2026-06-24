from django import forms
from .models import Employees

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employees
        fields = '__all__'

        widgets={
            'joining_date':forms.DateInput(attrs={'type':'date'})
        }