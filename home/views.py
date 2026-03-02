from django.shortcuts import render
from django.http import HttpResponse

from .forms import BookingForm
# Create your views here.
from .models import Departments, Doctors
def index(request):
    person={
        'name':'hafsa',
        'age':30,
        'place':'kollam'
    }
    return render(request,'index.html',person)
def about(request):
    return render(request,'about.html')
def booking(request):
    if request.method=="POST":
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,"confirmation.html")
    form=BookingForm()
    dict_form={
        'form':form
    }
    return render(request,'booking.html',dict_form)
def doctor(request):
    doc_dic={
        'doc':Doctors.objects.all()
    }
    return render(request,'doctors.html',doc_dic)
def contact(request):
    return render(request,'contact.html')
def department(request):
    dep_dic={
        'dep':Departments.objects.all()
    }
    return render(request,'department.html',dep_dic)
