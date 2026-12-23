from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('apps/', views.apps, name='apps'),
    path('apps/create/', views.createApps, name='createApps'),
    path('adminPanel/', views.adminPanel, name='adminPanel'),
    path('logout/', views.logout, name='logout'),
]