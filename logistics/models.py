from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
from django.utils import timezone


class LogisticsProvider(models.Model):
    PROVIDER_TYPE_CHOICES = [
        ('company', 'Logistics Company'),
        ('independent', 'Independent Driver'),
        ('platform', 'Platform Managed'),
    ]

    VEHICLE_TYPE_CHOICES = [
        ('motorcycle', 'Motorcycle'),
        ('van', 'Van'),
        ('pickup', 'Pickup Truck'),
        ('truck', 'Truck'),
        ('refrigerated', 'Refrigerated Truck'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='logistics_provider', null=True,
                                blank=True)
    company_name = models.CharField(max_length=255)
    provider_type = models.CharField(max_length=20, choices=PROVIDER_TYPE_CHOICES, default='independent')

    contact_person = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()

    registration_number = models.CharField(max_length=100, blank=True,
                                           help_text="Business registration or license number")
    tax_id = models.CharField(max_length=100, blank=True)

    service_counties = models.TextField(help_text="Counties served, comma-separated")
    service_radius_km = models.PositiveIntegerField(default=50, help_text="Maximum delivery radius in kilometers")

    vehicle_types = models.CharField(max_length=255, help_text="Types of vehicles available")
    total_vehicles = models.PositiveIntegerField(default=1)
    refrigerated_available = models.BooleanField(default=False)

    base_rate_per_km = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    minimum_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    is_verified = models.BooleanField(default=False)
    verified_date = models.DateTimeField(null=True, blank=True)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0,
                                         validators=[MinValueValidator(0), MaxValueValidator(5)])
    total_deliveries = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)
    accepts_new_orders = models.BooleanField(default=True)

    insurance_provider = models.CharField(max_length=255, blank=True)
    insurance_policy_number = models.CharField(max_length=100, blank=True)
    insurance_expiry = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Logistics Provider"
        verbose_name_plural = "Logistics Providers"

    def __str__(self):
        return f"{self.company_name} ({self.get_provider_type_display()})"

    def update_rating(self):
        ratings = self.deliveries.filter(rating__isnull=False).values_list('rating', flat=True)
        if ratings:
            self.average_rating = sum(ratings) / len(ratings)
            self.save()


class Vehicle(models.Model):
    VEHICLE_TYPE_CHOICES = [
        ('motorcycle', 'Motorcycle'),
        ('van', 'Van'),
        ('pickup', 'Pickup Truck'),
        ('truck', 'Truck'),
        ('refrigerated', 'Refrigerated Truck'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('on_delivery', 'On Delivery'),
        ('maintenance', 'Under Maintenance'),
        ('inactive', 'Inactive'),
    ]

    provider = models.ForeignKey(LogisticsProvider, on_delete=models.CASCADE, related_name='vehicles')
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES)

    make_model = models.CharField(max_length=255, help_text="e.g., Toyota Hilux, Isuzu NQR")
    registration_number = models.CharField(max_length=50, unique=True)
    year = models.PositiveIntegerField()
    color = models.CharField(max_length=50, blank=True)

    max_weight_kg = models.DecimalField(max_digits=10, decimal_places=2, help_text="Maximum load capacity in kg")
    max_volume_cubic_m = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    has_refrigeration = models.BooleanField(default=False)
    has_gps_tracking = models.BooleanField(default=False)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    current_location = models.CharField(max_length=255, blank=True)

    last_maintenance_date = models.DateField(null=True, blank=True)
    next_maintenance_due = models.DateField(null=True, blank=True)

    insurance_policy = models.CharField(max_length=100, blank=True)
    insurance_expiry = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Vehicle"
        verbose_name_plural = "Vehicles"

    def __str__(self):
        return f"{self.registration_number} - {self.make_model}"


class Driver(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('on_delivery', 'On Delivery'),
        ('off_duty', 'Off Duty'),
    ]

    provider = models.ForeignKey(LogisticsProvider, on_delete=models.CASCADE, related_name='drivers')
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='driver_profile', null=True, blank=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    id_number = models.CharField(max_length=50, unique=True)

    drivers_license_number = models.CharField(max_length=50, unique=True)
    license_expiry = models.DateField()
    license_categories = models.CharField(max_length=100, help_text="e.g., B, C, CE")

    assigned_vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True,
                                         related_name='current_driver')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')

    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0,
                                         validators=[MinValueValidator(0), MaxValueValidator(5)])
    total_deliveries = models.PositiveIntegerField(default=0)
    on_time_delivery_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0, help_text="Percentage")

    emergency_contact_name = models.CharField(max_length=255, blank=True)
    emergency_contact_phone = models.CharField(max_length=20, blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Driver"
        verbose_name_plural = "Drivers"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def update_rating(self):
        ratings = self.deliveries.filter(driver_rating__isnull=False).values_list('driver_rating', flat=True)
        if ratings:
            self.average_rating = sum(ratings) / len(ratings)
            self.save()


class Delivery(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Assignment'),
        ('assigned', 'Assigned to Driver'),
        ('picked_up', 'Picked Up'),
        ('in_transit', 'In Transit'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed Delivery'),
        ('cancelled', 'Cancelled'),
        ('returned', 'Returned to Sender'),
    ]

    DELIVERY_TYPE_CHOICES = [
        ('standard', 'Standard Delivery'),
        ('express', 'Express Delivery'),
        ('same_day', 'Same Day Delivery'),
        ('scheduled', 'Scheduled Delivery'),
    ]

    tracking_number = models.CharField(max_length=50, unique=True, editable=False)

    # Order References (can link to either retail or wholesale orders)
    # You'll need to add these foreign keys based on your order models
    # retail_order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, null=True, blank=True)
    # wholesale_order = models.ForeignKey('wholesale.WholesaleOrder', on_delete=models.CASCADE, null=True, blank=True)

    # Provider and Driver
    provider = models.ForeignKey(LogisticsProvider, on_delete=models.CASCADE, related_name='deliveries')
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries')

    # Sender Information
    sender_name = models.CharField(max_length=255)
    sender_phone = models.CharField(max_length=20)
    pickup_address = models.TextField()
    pickup_location_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    pickup_location_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    # Recipient Information
    recipient_name = models.CharField(max_length=255)
    recipient_phone = models.CharField(max_length=20)
    delivery_address = models.TextField()
    delivery_location_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    delivery_location_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    # Delivery Details
    delivery_type = models.CharField(max_length=20, choices=DELIVERY_TYPE_CHOICES, default='standard')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # Package Information
    package_description = models.TextField()
    estimated_weight_kg = models.DecimalField(max_digits=10, decimal_places=2)
    requires_refrigeration = models.BooleanField(default=False)
    fragile = models.BooleanField(default=False)
    special_instructions = models.TextField(blank=True)

    # Pricing
    distance_km = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2)

    # Scheduling
    scheduled_pickup_date = models.DateField(null=True, blank=True)
    scheduled_delivery_date = models.DateField(null=True, blank=True)
    estimated_delivery_time = models.DateTimeField(null=True, blank=True)

    # Actual Times
    assigned_at = models.DateTimeField(null=True, blank=True)
    picked_up_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)

    # Proof of Delivery
    recipient_signature = models.ImageField(upload_to='logistics/signatures/', null=True, blank=True)
    delivery_photo = models.ImageField(upload_to='logistics/delivery_photos/', null=True, blank=True)
    delivery_notes = models.TextField(blank=True)

    # Rating and Feedback
    rating = models.PositiveIntegerField(null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(5)])
    driver_rating = models.PositiveIntegerField(null=True, blank=True,
                                                validators=[MinValueValidator(1), MaxValueValidator(5)])
    feedback = models.TextField(blank=True)

    # Issues
    had_issues = models.BooleanField(default=False)
    issue_description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Delivery"
        verbose_name_plural = "Deliveries"
        ordering = ['-created_at']

    def __str__(self):
        return f"Delivery {self.tracking_number} - {self.get_status_display()}"

    def save(self, *args, **kwargs):
        if not self.tracking_number:
            # Generate unique tracking number
            import uuid
            self.tracking_number = f"SHM-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def calculate_delivery_fee(self):
        """Calculate delivery fee based on distance and delivery type"""
        if not self.provider:
            return 0

        base_fee = self.provider.base_rate_per_km * self.distance_km

        # Apply multipliers based on delivery type
        multipliers = {
            'standard': 1.0,
            'express': 1.5,
            'same_day': 2.0,
            'scheduled': 1.2,
        }

        total_fee = base_fee * multipliers.get(self.delivery_type, 1.0)

        # Apply minimum charge
        if total_fee < self.provider.minimum_charge:
            total_fee = self.provider.minimum_charge

        # Add refrigeration surcharge if needed
        if self.requires_refrigeration:
            total_fee += 500  # Fixed surcharge

        return total_fee


class DeliveryTracking(models.Model):
    """Tracking updates for deliveries"""
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE, related_name='tracking_updates')

    status = models.CharField(max_length=20, choices=Delivery.STATUS_CHOICES)
    location = models.CharField(max_length=255, blank=True)
    location_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    location_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    notes = models.TextField(blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Delivery Tracking Update"
        verbose_name_plural = "Delivery Tracking Updates"
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.delivery.tracking_number} - {self.get_status_display()} at {self.timestamp}"


class DeliveryRoute(models.Model):
    """Optimized routes for multiple deliveries"""
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE, related_name='routes')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='routes')

    route_name = models.CharField(max_length=255)
    route_date = models.DateField()

    # Route Details
    start_location = models.CharField(max_length=255)
    end_location = models.CharField(max_length=255)
    total_distance_km = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    estimated_duration_minutes = models.PositiveIntegerField(default=0)

    # Status
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')

    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Delivery Route"
        verbose_name_plural = "Delivery Routes"
        ordering = ['-route_date']

    def __str__(self):
        return f"{self.route_name} - {self.route_date}"


class RouteStop(models.Model):
    """Individual stops in a delivery route"""
    route = models.ForeignKey(DeliveryRoute, on_delete=models.CASCADE, related_name='stops')
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE, related_name='route_stops')

    stop_order = models.PositiveIntegerField(help_text="Order of this stop in the route")

    estimated_arrival = models.DateTimeField(null=True, blank=True)
    actual_arrival = models.DateTimeField(null=True, blank=True)

    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = "Route Stop"
        verbose_name_plural = "Route Stops"
        ordering = ['stop_order']
        unique_together = ['route', 'stop_order']

    def __str__(self):
        return f"Stop {self.stop_order} - {self.delivery.tracking_number}"


class DeliveryZone(models.Model):
    """Delivery zones with different pricing"""
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)

    # Geographic bounds (simplified - you might want to use PostGIS for proper geographic data)
    counties = models.TextField(help_text="Counties in this zone, comma-separated")
    cities = models.TextField(blank=True, help_text="Major cities in this zone, comma-separated")

    # Pricing
    base_delivery_fee = models.DecimalField(max_digits=10, decimal_places=2)
    per_km_rate = models.DecimalField(max_digits=8, decimal_places=2)

    standard_delivery_available = models.BooleanField(default=True)
    express_delivery_available = models.BooleanField(default=False)
    same_day_delivery_available = models.BooleanField(default=False)

    estimated_delivery_days_min = models.PositiveIntegerField(default=1)
    estimated_delivery_days_max = models.PositiveIntegerField(default=3)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Delivery Zone"
        verbose_name_plural = "Delivery Zones"

    def __str__(self):
        return self.name
