from django.urls import path
from . import views
from .views import HomePageView, ProductListView, ProductDetailView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('products/', ProductListView.as_view(), name='product_list'),
    path('product/<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path("farmer/dashboard/", views.farmer_dashboard, name="farmer_dashboard"),
    path("add/", views.add_product, name="add_product"),
    path("edit/<int:pk>/", views.edit_product, name="edit_product"),
    path("delete/<int:pk>/", views.delete_product, name="delete_product"),
    path("mpesa_pay/", views.mpesa_pay, name="mpesa_pay"),
]