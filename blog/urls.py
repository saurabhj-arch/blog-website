from django.urls import path, include
from . import views
from django.contrib import admin

urlpatterns = [
        path('', views.home, name = 'Homepage'),
        path('new/', views.createpost, name = 'create_post'),
        
        ]
