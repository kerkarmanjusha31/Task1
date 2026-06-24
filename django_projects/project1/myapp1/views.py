from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.

def timeview(request):
    date=datetime.datetime.now()
    msg="Hello Studnets!!!Very very Good"
    h=int(date.strftime("%H"))
    if h<12:
        msg+="Morning!!!"
    elif h<16:
        msg+="Afternoon!!!"
    elif h<22:
       msg+="Evening!!!"
    else:
        msg+="Night!!!"
    mydict={'date1':date,'msg1':msg}
    return render(request, 'index.html', context=mydict)