# from django.shortcuts import render
# from django.http import HttpResponse

# def play(request):
#     return HttpResponse('hello world')
# # Create your views here.

from django.template import loader
from django.http import HttpResponse 
# from django.shortcuts import render
from .models import Course
  # same name as your model

def course(request):

    # data = Studends.objects.all()
   

    data = Course.objects.all().values()
    template=loader.get_template('course.html')
    context={
        'data':data,
    }
    return HttpResponse(template.render(context,request))

def details(request, id):
    onecourse = Course.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'course': onecourse,
    }
    return HttpResponse(template.render(context, request))
    # return render(request, "course.html", {"courses": data})

def main(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())

def testing(request):
    template = loader.get_template('template.html')
    context={
        'fruits':['apple','bannana','cherry']
    }
    return HttpResponse(template.render(context,request))
    # return render(request, "course.html", {"courses": data})