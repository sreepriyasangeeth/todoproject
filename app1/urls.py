from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('add/', views.add_task, name='add_task'),
    path('update/', views.update_task, name='update_task'),
    path('delete/', views.delete_task, name='delete_task'),
    path('complete/', views.complete_task, name='complete_task'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]