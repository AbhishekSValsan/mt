from django.contrib import admin
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.medical_store,name='home'),
    path('register/', views.register_view, name='register'),
    path('add/', views.add_medicine, name='add_medicine'),
    path('list/', views.medicine_list, name='medicine_list'),
    path('edit/<int:pk>/', views.edit_medicine, name='edit_medicine'),
    path('delete/<int:pk>/', views.delete_medicine, name='delete_medicine'),
     path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
    # path('logout/', views.logout_view, name='logout'),
    # path('login/', views.login_view, name='login'),
]