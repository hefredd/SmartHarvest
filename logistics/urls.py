from django.urls import path
from . import views

app_name = 'logistics'

urlpatterns = [
    # Public pages
    path('', views.logistics_home, name='home'),
    path('track/', views.track_delivery, name='track_delivery'),
    path('track/<str:tracking_number>/', views.delivery_tracking_detail, name='delivery_tracking_detail'),
    path('zones/', views.delivery_zones, name='delivery_zones'),
    path('quote/', views.get_delivery_quote, name='get_delivery_quote'),

    # Provider registration and management
    path('provider/register/', views.provider_register, name='provider_register'),
    path('provider/dashboard/', views.provider_dashboard, name='provider_dashboard'),
    path('provider/profile/', views.provider_profile, name='provider_profile'),
    path('provider/profile/edit/', views.provider_profile_edit, name='provider_profile_edit'),

    # Vehicle management
    path('provider/vehicles/', views.vehicle_list, name='vehicle_list'),
    path('provider/vehicles/add/', views.vehicle_add, name='vehicle_add'),
    path('provider/vehicles/<int:pk>/edit/', views.vehicle_edit, name='vehicle_edit'),
    path('provider/vehicles/<int:pk>/delete/', views.vehicle_delete, name='vehicle_delete'),

    # Driver management
    path('provider/drivers/', views.driver_list, name='driver_list'),
    path('provider/drivers/add/', views.driver_add, name='driver_add'),
    path('provider/drivers/<int:pk>/edit/', views.driver_edit, name='driver_edit'),
    path('provider/drivers/<int:pk>/delete/', views.driver_delete, name='driver_delete'),

    # Delivery management
    path('provider/deliveries/', views.provider_deliveries, name='provider_deliveries'),
    path('provider/deliveries/<str:tracking_number>/', views.provider_delivery_detail, name='provider_delivery_detail'),
    path('provider/deliveries/<str:tracking_number>/update/', views.update_delivery_status,
         name='update_delivery_status'),
    path('provider/deliveries/<str:tracking_number>/assign/', views.assign_delivery, name='assign_delivery'),

    # Route management
    path('provider/routes/', views.route_list, name='route_list'),
    path('provider/routes/create/', views.route_create, name='route_create'),
    path('provider/routes/<int:pk>/', views.route_detail, name='route_detail'),
    path('provider/routes/<int:pk>/start/', views.route_start, name='route_start'),
    path('provider/routes/<int:pk>/complete/', views.route_complete, name='route_complete'),

    # Driver app views
    path('driver/dashboard/', views.driver_dashboard, name='driver_dashboard'),
    path('driver/deliveries/', views.driver_deliveries, name='driver_deliveries'),
    path('driver/deliveries/<str:tracking_number>/', views.driver_delivery_detail, name='driver_delivery_detail'),
    path('driver/deliveries/<str:tracking_number>/pickup/', views.mark_pickup, name='mark_pickup'),
    path('driver/deliveries/<str:tracking_number>/deliver/', views.mark_delivered, name='mark_delivered'),

    # Customer delivery requests
    path('request/', views.delivery_request, name='delivery_request'),
    path('my-deliveries/', views.customer_deliveries, name='customer_deliveries'),
    path('my-deliveries/<str:tracking_number>/', views.customer_delivery_detail, name='customer_delivery_detail'),
]