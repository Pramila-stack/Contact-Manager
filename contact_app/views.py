from turtle import title
from django.http import HttpResponseRedirect
from django.shortcuts import render

from contact_app.models import Student

# Create your views here.
def student_list(request):
    students = Student.objects.all()
    return render(
        request,
        "student_list.html",
        {"students":students}
    )

def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return HttpResponseRedirect("/") 

def create_student(request):
    if request.method == "GET":
        return render(
            request,
            "create_student.html",)
    
    else:
        name = request.POST['name']
        phone = request.POST['phone']
        email = request.POST['email']
        Student.objects.create(name=name,phone=phone,email=email)
        return HttpResponseRedirect("/")
    
def update_student(request,id):
    if request.method == "GET":
        student = Student.objects.get(id=id)
        return render(
            request,
            "update_student.html",
            {"student":student}
        )
    else:
        student = Student.objects.get(id=id)
        student.name = request.POST['name']
        student.phone = request.POST['phone']
        student.email = request.POST['email']
        student.save()
        return HttpResponseRedirect("/")