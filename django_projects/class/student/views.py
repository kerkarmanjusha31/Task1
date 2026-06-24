from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    name = "Apurva"
    College = "Yahwantra Bhonsale Institute of Technology"
    Class = "TYCO"
    age = 17
    email = "apurvasawant29@gmail.com"
    phoneno = 9420105073

    mydict = {
        'name1': name,
        'College1': College,
        'Class1': Class,
        'age1': age,
        'email1': email,
        'phoneno1': phoneno
    }

    return render(request, 'index.html', context=mydict)