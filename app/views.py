from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *
# Create your views here.
def insert_student(request):
    ESMFO=StudentMF()
    d={'ESMFO':ESMFO}
    if request.method=='POST':
        SDFO=StudentMF(request.POST)
        if SDFO.is_valid():
            SDFO.save()
            return HttpResponse('data is created')
        else:
            return HttpResponse('Invalid data')
    return render(request,'insert_student.html',d)

