from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count, Avg, Sum
from django.utils import timezone
from django.http import JsonResponse
from .models import (
    LogisticsProvider, Vehicle, Driver, Delivery,
    DeliveryTracking, DeliveryRoute, RouteStop, DeliveryZone
)
from .forms import (
    LogisticsProviderForm, VehicleForm, DriverForm,
    DeliveryForm, DeliveryTrackingForm, DeliveryRouteForm,
    DeliveryRequestForm
)


# ============================================================================
# PUBLIC VIEWS
# ============================================================================

def logistics_home(request):
    """Logistics landing page"""
    total_providers = LogisticsProvider.objects.filter(is_active=True).count()
    total_deliveries = Delivery.objects.filter(status='delivered').count()
    delivery_zones = DeliveryZone.objects.filter(is_active=True)

    # Get sample providers
    featured_providers = LogisticsProvider.objects.filter(
        is_verified=True,
        is_active=True
    ).order_by('-average_rating')[:3]

    context = {
        'total_providers': total_providers,
        'total_deliveries': total_deliveries,
        'delivery_zones': delivery_zones,
        'featured_providers': featured_providers,
    }
    return render(request, 'logistics/logistics_home.html', context)


def track_delivery(request):
    """Track delivery by tracking number"""
    tracking_number = request.GET.get('tracking_number', '').strip()

    if tracking_number:
        try:
            delivery = Delivery.objects.get(tracking_number=tracking_number)
            return redirect('logistics:delivery_tracking_detail', tracking_number=tracking_number)
        except Delivery.DoesNotExist:
            messages.error(request, f'No delivery found with tracking number: {tracking_number}')

    return render(request, 'logistics/track_delivery.html')


def delivery_tracking_detail(request, tracking_number):
    """Detailed tracking information"""
    delivery = get_object_or_404(Delivery, tracking_number=tracking_number)
    tracking_updates = delivery.tracking_updates.all()

    context = {
        'delivery': delivery,
        'tracking_updates': tracking_updates,
    }
    return render(request, 'logistics/delivery_tracking_detail.html', context)


def delivery_zones(request):
    """List all delivery zones and coverage"""
    zones = DeliveryZone.objects.filter(is_active=True)

    context = {
        'zones': zones,
    }
    return render(request, 'logistics/delivery_zones.html', context)


def get_delivery_quote(request):
    """Get a delivery quote"""
    if request.method == 'POST':
        pickup_location = request.POST.get('pickup_location')
        delivery_location = request.POST.get('delivery_location')
        weight_kg = float(request.POST.get('weight_kg', 0))
        delivery_type = request.POST.get('delivery_type', 'standard')

        # Calculate distance (simplified - in production use Google Maps API)
        distance_km = 50  # Placeholder

        # Find providers
        providers = LogisticsProvider.objects.filter(is_active=True, accepts_new_orders=True)

        quotes = []
        for provider in providers:
            base_fee = provider.base_rate_per_km * distance_km
            if base_fee < provider.minimum_charge:
                base_fee = provider.minimum_charge

            quotes.append({
                'provider': provider,
                'fee': base_fee,
                'estimated_days': 2,
            })

        context = {
            'quotes': quotes,
            'distance_km': distance_km,
            'pickup_location': pickup_location,
            'delivery_location': delivery_location,
        }
        return render(request, 'logistics/delivery_quote_results.html', context)

    return render(request, 'logistics/get_delivery_quote.html')


# ============================================================================
# PROVIDER VIEWS
# ============================================================================

def provider_register(request):
    """Register as a logistics provider"""
    if request.method == 'POST':
        form = LogisticsProviderForm(request.POST)
        if form.is_valid():
            provider = form.save(commit=False)
            provider.user = request.user
            provider.save()
            messages.success(request, 'Your logistics provider account has been created! Pending verification.')
            return redirect('logistics:provider_dashboard')
    else:
        form = LogisticsProviderForm()

    return render(request, 'logistics/provider_register.html', {'form': form})


@login_required
def provider_dashboard(request):
    """Provider dashboard"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.info(request, 'Please register as a logistics provider first.')
        return redirect('logistics:provider_register')

    # Statistics
    total_deliveries = provider.deliveries.count()
    active_deliveries = provider.deliveries.filter(
        status__in=['assigned', 'picked_up', 'in_transit', 'out_for_delivery']
    ).count()
    completed_today = provider.deliveries.filter(
        status='delivered',
        delivered_at__date=timezone.now().date()
    ).count()

    revenue_stats = provider.deliveries.filter(
        status='delivered'
    ).aggregate(
        total=Sum('delivery_fee'),
        avg=Avg('delivery_fee')
    )

    # Recent deliveries
    recent_deliveries = provider.deliveries.order_by('-created_at')[:10]

    # Available drivers
    available_drivers = provider.drivers.filter(status='available', is_active=True)

    context = {
        'provider': provider,
        'total_deliveries': total_deliveries,
        'active_deliveries': active_deliveries,
        'completed_today': completed_today,
        'total_revenue': revenue_stats['total'] or 0,
        'avg_revenue': revenue_stats['avg'] or 0,
        'recent_deliveries': recent_deliveries,
        'available_drivers': available_drivers,
    }
    return render(request, 'logistics/provider_dashboard.html', context)


@login_required
def provider_profile(request):
    """View provider profile"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.error(request, 'Provider profile not found.')
        return redirect('logistics:provider_register')

    context = {
        'provider': provider,
    }
    return render(request, 'logistics/provider_profile.html', context)


@login_required
def provider_profile_edit(request):
    """Edit provider profile"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.error(request, 'Provider profile not found.')
        return redirect('logistics:provider_register')

    if request.method == 'POST':
        form = LogisticsProviderForm(request.POST, instance=provider)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('logistics:provider_profile')
    else:
        form = LogisticsProviderForm(instance=provider)

    return render(request, 'logistics/provider_profile_edit.html', {'form': form})


# ============================================================================
# VEHICLE MANAGEMENT
# ============================================================================

@login_required
def vehicle_list(request):
    """List provider's vehicles"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.error(request, 'Please register as a provider first.')
        return redirect('logistics:provider_register')

    vehicles = provider.vehicles.all()

    context = {
        'vehicles': vehicles,
    }
    return render(request, 'logistics/vehicle_list.html', context)


@login_required
def vehicle_add(request):
    """Add a new vehicle"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.error(request, 'Please register as a provider first.')
        return redirect('logistics:provider_register')

    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.provider = provider
            vehicle.save()
            messages.success(request, f'Vehicle {vehicle.registration_number} added successfully!')
            return redirect('logistics:vehicle_list')
    else:
        form = VehicleForm()

    return render(request, 'logistics/vehicle_form.html', {'form': form})


@login_required
def vehicle_edit(request, pk):
    """Edit a vehicle"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    vehicle = get_object_or_404(Vehicle, pk=pk, provider=provider)

    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vehicle updated successfully!')
            return redirect('logistics:vehicle_list')
    else:
        form = VehicleForm(instance=vehicle)

    context = {
        'form': form,
        'vehicle': vehicle,
    }
    return render(request, 'logistics/vehicle_form.html', context)


@login_required
def vehicle_delete(request, pk):
    """Delete a vehicle"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    vehicle = get_object_or_404(Vehicle, pk=pk, provider=provider)

    if request.method == 'POST':
        vehicle.delete()
        messages.success(request, 'Vehicle deleted successfully!')
        return redirect('logistics:vehicle_list')

    return render(request, 'logistics/vehicle_confirm_delete.html', {'vehicle': vehicle})


# ============================================================================
# DRIVER MANAGEMENT
# ============================================================================

@login_required
def driver_list(request):
    """List provider's drivers"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.error(request, 'Please register as a provider first.')
        return redirect('logistics:provider_register')

    drivers = provider.drivers.all()

    context = {
        'drivers': drivers,
    }
    return render(request, 'logistics/driver_list.html', context)


@login_required
def driver_add(request):
    """Add a new driver"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        messages.error(request, 'Please register as a provider first.')
        return redirect('logistics:provider_register')

    if request.method == 'POST':
        form = DriverForm(request.POST)
        if form.is_valid():
            driver = form.save(commit=False)
            driver.provider = provider
            driver.save()
            messages.success(request, f'Driver {driver.first_name} {driver.last_name} added successfully!')
            return redirect('logistics:driver_list')
    else:
        form = DriverForm()

    return render(request, 'logistics/driver_form.html', {'form': form})


@login_required
def driver_edit(request, pk):
    """Edit a driver"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    driver = get_object_or_404(Driver, pk=pk, provider=provider)

    if request.method == 'POST':
        form = DriverForm(request.POST, instance=driver)
        if form.is_valid():
            form.save()
            messages.success(request, 'Driver updated successfully!')
            return redirect('logistics:driver_list')
    else:
        form = DriverForm(instance=driver)

    context = {
        'form': form,
        'driver': driver,
    }
    return render(request, 'logistics/driver_form.html', context)


@login_required
def driver_delete(request, pk):
    """Delete a driver"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    driver = get_object_or_404(Driver, pk=pk, provider=provider)

    if request.method == 'POST':
        driver.delete()
        messages.success(request, 'Driver deleted successfully!')
        return redirect('logistics:driver_list')

    return render(request, 'logistics/driver_confirm_delete.html', {'driver': driver})


# ============================================================================
# DELIVERY MANAGEMENT
# ============================================================================

@login_required
def provider_deliveries(request):
    """List all deliveries for provider"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    deliveries = provider.deliveries.all()

    # Filter by status
    status = request.GET.get('status')
    if status:
        deliveries = deliveries.filter(status=status)

    context = {
        'deliveries': deliveries,
        'current_status': status,
    }
    return render(request, 'logistics/provider_deliveries.html', context)


@login_required
def provider_delivery_detail(request, tracking_number):
    """Detailed view of a delivery for provider"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    delivery = get_object_or_404(Delivery, tracking_number=tracking_number, provider=provider)
    tracking_updates = delivery.tracking_updates.all()

    context = {
        'delivery': delivery,
        'tracking_updates': tracking_updates,
    }
    return render(request, 'logistics/provider_delivery_detail.html', context)


@login_required
def update_delivery_status(request, tracking_number):
    """Update delivery status"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    delivery = get_object_or_404(Delivery, tracking_number=tracking_number, provider=provider)

    if request.method == 'POST':
        form = DeliveryTrackingForm(request.POST)
        if form.is_valid():
            tracking = form.save(commit=False)
            tracking.delivery = delivery
            tracking.updated_by = request.user
            tracking.save()

            # Update delivery status
            delivery.status = tracking.status
            delivery.save()

            messages.success(request, 'Delivery status updated!')
            return redirect('logistics:provider_delivery_detail', tracking_number=tracking_number)
    else:
        form = DeliveryTrackingForm(initial={'status': delivery.status})

    context = {
        'form': form,
        'delivery': delivery,
    }
    return render(request, 'logistics/update_delivery_status.html', context)


@login_required
def assign_delivery(request, tracking_number):
    """Assign delivery to driver"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    delivery = get_object_or_404(Delivery, tracking_number=tracking_number, provider=provider)

    if request.method == 'POST':
        driver_id = request.POST.get('driver_id')
        vehicle_id = request.POST.get('vehicle_id')

        driver = get_object_or_404(Driver, pk=driver_id, provider=provider)
        vehicle = get_object_or_404(Vehicle, pk=vehicle_id, provider=provider)

        delivery.driver = driver
        delivery.vehicle = vehicle
        delivery.status = 'assigned'
        delivery.assigned_at = timezone.now()
        delivery.save()

        # Create tracking update
        DeliveryTracking.objects.create(
            delivery=delivery,
            status='assigned',
            notes=f'Assigned to {driver.first_name} {driver.last_name}',
            updated_by=request.user
        )

        messages.success(request, f'Delivery assigned to {driver.first_name} {driver.last_name}')
        return redirect('logistics:provider_delivery_detail', tracking_number=tracking_number)

    available_drivers = provider.drivers.filter(status='available', is_active=True)
    available_vehicles = provider.vehicles.filter(status='available')

    context = {
        'delivery': delivery,
        'available_drivers': available_drivers,
        'available_vehicles': available_vehicles,
    }
    return render(request, 'logistics/assign_delivery.html', context)


# ============================================================================
# ROUTE MANAGEMENT
# ============================================================================

@login_required
def route_list(request):
    """List delivery routes"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    routes = DeliveryRoute.objects.filter(driver__provider=provider)

    context = {
        'routes': routes,
    }
    return render(request, 'logistics/route_list.html', context)


@login_required
def route_create(request):
    """Create a new delivery route"""
    try:
        provider = request.user.logistics_provider
    except LogisticsProvider.DoesNotExist:
        return redirect('logistics:provider_register')

    if request.method == 'POST':
        form = DeliveryRouteForm(request.POST)
        if form.is_valid():
            route = form.save()
            messages.success(request, f'Route "{route.route_name}" created successfully!')
            return redirect('logistics:route_detail', pk=route.pk)
    else:
        form = DeliveryRouteForm()

    return render(request, 'logistics/route_form.html', {'form': form})


@login_required
def route_detail(request, pk):
    """View route details"""
    route = get_object_or_404(DeliveryRoute, pk=pk)

    context = {
        'route': route,
    }
    return render(request, 'logistics/route_detail.html', context)


@login_required
def route_start(request, pk):
    """Start a delivery route"""
    route = get_object_or_404(DeliveryRoute, pk=pk)

    route.status = 'active'
    route.started_at = timezone.now()
    route.save()

    messages.success(request, f'Route "{route.route_name}" started!')
    return redirect('logistics:route_detail', pk=pk)


@login_required
def route_complete(request, pk):
    """Complete a delivery route"""
    route = get_object_or_404(DeliveryRoute, pk=pk)

    route.status = 'completed'
    route.completed_at = timezone.now()
    route.save()

    messages.success(request, f'Route "{route.route_name}" completed!')
    return redirect('logistics:route_list')


# ============================================================================
# DRIVER APP VIEWS
# ============================================================================

@login_required
def driver_dashboard(request):
    """Driver dashboard"""
    try:
        driver = request.user.driver_profile
    except Driver.DoesNotExist:
        messages.error(request, 'Driver profile not found.')
        return redirect('logistics:home')

    # Today's deliveries
    todays_deliveries = driver.deliveries.filter(
        scheduled_delivery_date=timezone.now().date()
    )

    # Active deliveries
    active_deliveries = driver.deliveries.filter(
        status__in=['assigned', 'picked_up', 'in_transit', 'out_for_delivery']
    )

    context = {
        'driver': driver,
        'todays_deliveries': todays_deliveries,
        'active_deliveries': active_deliveries,
    }
    return render(request, 'logistics/driver_dashboard.html', context)


@login_required
def driver_deliveries(request):
    """List driver's deliveries"""
    try:
        driver = request.user.driver_profile
    except Driver.DoesNotExist:
        return redirect('logistics:home')

    deliveries = driver.deliveries.all()

    context = {
        'deliveries': deliveries,
    }
    return render(request, 'logistics/driver_deliveries.html', context)


@login_required
def driver_delivery_detail(request, tracking_number):
    """Driver view of delivery details"""
    try:
        driver = request.user.driver_profile
    except Driver.DoesNotExist:
        return redirect('logistics:home')

    delivery = get_object_or_404(Delivery, tracking_number=tracking_number, driver=driver)

    context = {
        'delivery': delivery,
    }
    return render(request, 'logistics/driver_delivery_detail.html', context)


@login_required
def mark_pickup(request, tracking_number):
    """Mark delivery as picked up"""
    try:
        driver = request.user.driver_profile
    except Driver.DoesNotExist:
        return redirect('logistics:home')

    delivery = get_object_or_404(Delivery, tracking_number=tracking_number, driver=driver)

    delivery.status = 'picked_up'
    delivery.picked_up_at = timezone.now()
    delivery.save()

    DeliveryTracking.objects.create(
        delivery=delivery,
        status='picked_up',
        notes='Package picked up from sender',
        updated_by=request.user
    )

    messages.success(request, 'Delivery marked as picked up!')
    return redirect('logistics:driver_delivery_detail', tracking_number=tracking_number)


@login_required
def mark_delivered(request, tracking_number):
    """Mark delivery as delivered"""
    try:
        driver = request.user.driver_profile
    except Driver.DoesNotExist:
        return redirect('logistics:home')

    delivery = get_object_or_404(Delivery, tracking_number=tracking_number, driver=driver)

    if request.method == 'POST':
        delivery.status = 'delivered'
        delivery.delivered_at = timezone.now()
        delivery.delivery_notes = request.POST.get('delivery_notes', '')

        # Handle file uploads
        if 'recipient_signature' in request.FILES:
            delivery.recipient_signature = request.FILES['recipient_signature']
        if 'delivery_photo' in request.FILES:
            delivery.delivery_photo = request.FILES['delivery_photo']

        delivery.save()

        DeliveryTracking.objects.create(
            delivery=delivery,
            status='delivered',
            notes='Package delivered successfully',
            updated_by=request.user
        )

        messages.success(request, 'Delivery marked as completed!')
        return redirect('logistics:driver_deliveries')

    return render(request, 'logistics/mark_delivered.html', {'delivery': delivery})


# ============================================================================
# CUSTOMER DELIVERY REQUESTS
# ============================================================================

@login_required
def delivery_request(request):
    """Customer request for delivery"""
    if request.method == 'POST':
        form = DeliveryRequestForm(request.POST)
        if form.is_valid():
            delivery = form.save(commit=False)
            # Additional processing
            delivery.save()
            messages.success(request, f'Delivery request created! Tracking number: {delivery.tracking_number}')
            return redirect('logistics:customer_delivery_detail', tracking_number=delivery.tracking_number)
    else:
        form = DeliveryRequestForm()

    return render(request, 'logistics/delivery_request.html', {'form': form})


@login_required
def customer_deliveries(request):
    """List customer's deliveries"""
    # This assumes you have a way to link deliveries to customers
    # You might need to adjust based on your order system
    deliveries = Delivery.objects.filter(sender_phone=request.user.phone)  # Example

    context = {
        'deliveries': deliveries,
    }
    return render(request, 'logistics/customer_deliveries.html', context)


@login_required
def customer_delivery_detail(request, tracking_number):
    """Customer view of delivery details"""
    delivery = get_object_or_404(Delivery, tracking_number=tracking_number)
    tracking_updates = delivery.tracking_updates.all()

    context = {
        'delivery': delivery,
        'tracking_updates': tracking_updates,
    }
    return render(request, 'logistics/customer_delivery_detail.html', context)