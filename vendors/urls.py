from django.urls import path
from .views import VendorListView, VendorDetailView
from . import views

urlpatterns = [
    path('vendors/', VendorListView.as_view(), name='vendor_list'),
    path('vendors/<int:pk>/', VendorDetailView.as_view(), name='vendor_detail'),
    path("dashboard/", views.farmer_dashboard, name='farmer_dashboard'),
]