from django.contrib import admin
from .models import (
    LogisticsProvider, Vehicle, Driver, Delivery,
    DeliveryTracking, DeliveryRoute, RouteStop, DeliveryZone
)


@admin.register(LogisticsProvider)
class LogisticsProviderAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'provider_type', 'phone', 'is_verified', 'is_active', 'average_rating',
                    'total_deliveries']
    list_filter = ['provider_type', 'is_verified', 'is_active', 'refrigerated_available']
    search_fields = ['company_name', 'contact_person', 'phone', 'email', 'registration_number']
    readonly_fields = ['average_rating', 'total_deliveries', 'created_at', 'updated_at']

    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'company_name', 'provider_type', 'contact_person', 'phone', 'email')
        }),
        ('Business Details', {
            'fields': ('registration_number', 'tax_id')
        }),
        ('Service Area', {
            'fields': ('service_counties', 'service_radius_km')
        }),
        ('Fleet Information', {
            'fields': ('vehicle_types', 'total_vehicles', 'refrigerated_available')
        }),
        ('Pricing', {
            'fields': ('base_rate_per_km', 'minimum_charge')
        }),
        ('Verification & Rating', {
            'fields': ('is_verified', 'verified_date', 'average_rating', 'total_deliveries')
        }),
        ('Availability', {
            'fields': ('is_active', 'accepts_new_orders')
        }),
        ('Insurance', {
            'fields': ('insurance_provider', 'insurance_policy_number', 'insurance_expiry')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['registration_number', 'provider', 'vehicle_type', 'make_model', 'status', 'has_gps_tracking']
    list_filter = ['vehicle_type', 'status', 'has_refrigeration', 'has_gps_tracking']
    search_fields = ['registration_number', 'make_model', 'provider__company_name']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Vehicle Details', {
            'fields': ('provider', 'vehicle_type', 'make_model', 'registration_number', 'year', 'color')
        }),
        ('Capacity', {
            'fields': ('max_weight_kg', 'max_volume_cubic_m')
        }),
        ('Features', {
            'fields': ('has_refrigeration', 'has_gps_tracking')
        }),
        ('Status', {
            'fields': ('status', 'current_location')
        }),
        ('Maintenance', {
            'fields': ('last_maintenance_date', 'next_maintenance_due')
        }),
        ('Insurance', {
            'fields': ('insurance_policy', 'insurance_expiry')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'provider', 'phone', 'status', 'average_rating', 'total_deliveries']
    list_filter = ['status', 'is_active', 'provider']
    search_fields = ['first_name', 'last_name', 'phone', 'id_number', 'drivers_license_number']
    readonly_fields = ['average_rating', 'total_deliveries', 'on_time_delivery_rate', 'created_at', 'updated_at']

    fieldsets = (
        ('Personal Information', {
            'fields': ('provider', 'user', 'first_name', 'last_name', 'phone', 'email', 'id_number')
        }),
        ('License Information', {
            'fields': ('drivers_license_number', 'license_expiry', 'license_categories')
        }),
        ('Assignment', {
            'fields': ('assigned_vehicle', 'status')
        }),
        ('Performance', {
            'fields': ('average_rating', 'total_deliveries', 'on_time_delivery_rate')
        }),
        ('Emergency Contact', {
            'fields': ('emergency_contact_name', 'emergency_contact_phone')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class DeliveryTrackingInline(admin.TabularInline):
    model = DeliveryTracking
    extra = 0
    readonly_fields = ['timestamp']


@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['tracking_number', 'provider', 'driver', 'status', 'delivery_type', 'scheduled_delivery_date',
                    'delivered_at']
    list_filter = ['status', 'delivery_type', 'requires_refrigeration', 'had_issues', 'created_at']
    search_fields = ['tracking_number', 'recipient_name', 'recipient_phone', 'sender_name']
    readonly_fields = ['tracking_number', 'created_at', 'updated_at']
    inlines = [DeliveryTrackingInline]
    date_hierarchy = 'created_at'

    fieldsets = (
        ('Tracking', {
            'fields': ('tracking_number', 'provider', 'driver', 'vehicle', 'status', 'delivery_type')
        }),
        ('Sender Information', {
            'fields': ('sender_name', 'sender_phone', 'pickup_address', 'pickup_location_lat', 'pickup_location_lng')
        }),
        ('Recipient Information', {
            'fields': ('recipient_name', 'recipient_phone', 'delivery_address', 'delivery_location_lat',
                       'delivery_location_lng')
        }),
        ('Package Information', {
            'fields': ('package_description', 'estimated_weight_kg', 'requires_refrigeration', 'fragile',
                       'special_instructions')
        }),
        ('Pricing & Distance', {
            'fields': ('distance_km', 'delivery_fee')
        }),
        ('Scheduling', {
            'fields': ('scheduled_pickup_date', 'scheduled_delivery_date', 'estimated_delivery_time')
        }),
        ('Actual Times', {
            'fields': ('assigned_at', 'picked_up_at', 'delivered_at')
        }),
        ('Proof of Delivery', {
            'fields': ('recipient_signature', 'delivery_photo', 'delivery_notes')
        }),
        ('Rating & Feedback', {
            'fields': ('rating', 'driver_rating', 'feedback')
        }),
        ('Issues', {
            'fields': ('had_issues', 'issue_description')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(DeliveryTracking)
class DeliveryTrackingAdmin(admin.ModelAdmin):
    list_display = ['delivery', 'status', 'location', 'timestamp', 'updated_by']
    list_filter = ['status', 'timestamp']
    search_fields = ['delivery__tracking_number', 'location', 'notes']
    readonly_fields = ['timestamp']
    date_hierarchy = 'timestamp'


class RouteStopInline(admin.TabularInline):
    model = RouteStop
    extra = 1
    readonly_fields = ['completed_at']


@admin.register(DeliveryRoute)
class DeliveryRouteAdmin(admin.ModelAdmin):
    list_display = ['route_name', 'driver', 'vehicle', 'route_date', 'status', 'total_distance_km']
    list_filter = ['status', 'route_date']
    search_fields = ['route_name', 'driver__first_name', 'driver__last_name']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [RouteStopInline]
    date_hierarchy = 'route_date'

    fieldsets = (
        ('Route Information', {
            'fields': ('driver', 'vehicle', 'route_name', 'route_date')
        }),
        ('Route Details', {
            'fields': ('start_location', 'end_location', 'total_distance_km', 'estimated_duration_minutes')
        }),
        ('Status', {
            'fields': ('status', 'started_at', 'completed_at')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(RouteStop)
class RouteStopAdmin(admin.ModelAdmin):
    list_display = ['route', 'delivery', 'stop_order', 'completed', 'estimated_arrival', 'actual_arrival']
    list_filter = ['completed', 'route__route_date']
    search_fields = ['route__route_name', 'delivery__tracking_number']


@admin.register(DeliveryZone)
class DeliveryZoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'base_delivery_fee', 'per_km_rate', 'is_active', 'standard_delivery_available']
    list_filter = ['is_active', 'standard_delivery_available', 'express_delivery_available',
                   'same_day_delivery_available']
    search_fields = ['name', 'counties', 'cities']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Zone Information', {
            'fields': ('name', 'description')
        }),
        ('Geographic Coverage', {
            'fields': ('counties', 'cities')
        }),
        ('Pricing', {
            'fields': ('base_delivery_fee', 'per_km_rate')
        }),
        ('Service Availability', {
            'fields': ('standard_delivery_available', 'express_delivery_available', 'same_day_delivery_available')
        }),
        ('Delivery Time', {
            'fields': ('estimated_delivery_days_min', 'estimated_delivery_days_max')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )