from django.template import loader
from django.http import HttpResponse 
# from django.shortcuts import render
from .models import Member
  # same name as your model

def members(request):

    # data = Studends.objects.all()
   

    mymembers = Member.objects.all().values()
    template=loader.get_template('all_members.html')
    context={
        'mymembers':mymembers,
    }
    return HttpResponse(template.render(context,request))

# def details(request, id):
#     mymember = Member.objects.get(id=id)
#     template = loader.get_template('details.html')
#     context = {
#         'mymembers': mymember,
#     }
#     return HttpResponse(template.render(context, request))
#     # return render(request, "course.html", {"courses": data})

# def main(request):
#     template = loader.get_template('main.html')
#     return HttpResponse(template.render())
# def testing(request):
#     mymembers = Member.objects.all().values()
#     template = loader.get_template('template.html')
    
#     context = {
#     'x':["apple","bannana","orange"],
#     'y':["apple","bannana","orange"],
#     'mymembers': mymembers,
#     'greeting': 1,
#     'day': 'Friday'
# }
    
    
#     return HttpResponse(template.render(context, request))
from django.shortcuts import render

def testing(request):
    return render(request, 'template.html')
    # return render(request, "course.html", {"courses": data})