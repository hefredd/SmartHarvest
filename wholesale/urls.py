from django.urls import path
from . import views

app_name = 'wholesale'

urlpatterns = [
    # Main wholesale pages
    path('', views.wholesale_home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),

    # Buyer registration and profile
    path('register/', views.buyer_register, name='buyer_register'),
    path('profile/', views.buyer_profile, name='buyer_profile'),
    path('profile/edit/', views.buyer_profile_edit, name='buyer_profile_edit'),

    # Quote requests
    path('quote/request/', views.quote_request_create, name='quote_request_create'),
    path('quote/request/<int:product_id>/', views.quote_request_create, name='quote_request_create_product'),
    path('quote/list/', views.quote_request_list, name='quote_request_list'),
    path('quote/<int:pk>/', views.quote_request_detail, name='quote_request_detail'),

    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/<str:order_number>/', views.order_detail, name='order_detail'),
    path('orders/create/', views.order_create, name='order_create'),

    # Farmer/Vendor views
    path('vendor/dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('vendor/products/', views.vendor_products, name='vendor_products'),
    path('vendor/products/add/', views.vendor_product_add, name='vendor_product_add'),
    path('vendor/products/<int:pk>/edit/', views.vendor_product_edit, name='vendor_product_edit'),
    path('vendor/quotes/', views.vendor_quotes, name='vendor_quotes'),
    path('vendor/quotes/<int:pk>/respond/', views.vendor_quote_respond, name='vendor_quote_respond'),
    path('vendor/orders/', views.vendor_orders, name='vendor_orders'),

    # Contracts
    path('contracts/', views.contract_list, name='contract_list'),
    path('contracts/<str:contract_number>/', views.contract_detail, name='contract_detail'),
]