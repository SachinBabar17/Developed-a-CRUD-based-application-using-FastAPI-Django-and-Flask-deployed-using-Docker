from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('add/', views.add_user),
    path('edit/<int:id>/', views.edit_user),
    path('delete/<int:id>/', views.delete_user),
    path('api/users/', views.api_users),
]
