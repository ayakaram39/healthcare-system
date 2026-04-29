# from django.urls import path
# from . import views

# urlpatterns=[
#     path('play/',views.play,name='play')
# ]

# from django.urls import path
# from . import views

# urlpatterns=[
#     path('play/',views.members,name='play')
# ]
from django.urls import path
from . import views

urlpatterns = [
    path('',views.main,name='main'),
    path("course/", views.course, name="course"),
    path('course/details/<int:id>',views.details,name='details'),
    path('testing/',views.testing,name='testing')
]
   
