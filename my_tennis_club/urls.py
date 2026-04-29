# from django.contrib import admin
# from django.urls import include,path

# urlpatterns=[
#     path('',include('members.urls')),
#     path('admin/',admin.site.urls)
# ]
# from django.contrib import admin
# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('members.urls')),   
# ]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('healthcare.urls')),
]