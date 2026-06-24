from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    name = "Gauri"
    College = "Yahwantra Bhonsale Institute of Technology"
    Class = "TYCO"
    age = 18
    email = "gaurisawant1024@gmail.com"
    phoneno = 9175050309

    mydict = {
        'name1': name,
        'College1': College,
        'Class1': Class,
        'age1': age,
        'email1': email,
        'phoneno1': phoneno
    }

    return render(request, 'index.html', context=mydict)