from django.shortcuts import render
from template.models import employee
# Create your views here.

def inicio(request):
    return render(request, 'practica.html' )

def names(request):
    dicc = {"nombres": ["enrique","javi","sofi","martina","marta"]}
    return render(request,'practica.html', dicc)

def employees(request):
    empleados=  employee.objects.all()
    data= {'empleados': empleados}
    return render(request, 'practica2.html', data)
