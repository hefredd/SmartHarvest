from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('logout/', views.user_logout, name='logout'),
    path('login/', views.custom_login, name='login'),
    path('register/buyer/', views.register_buyer, name='register_buyer'),
    path("register/farmer/", views.register_farmer, name="register_farmer"),
]