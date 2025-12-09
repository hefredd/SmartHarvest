from django import forms
from .models import (
    LogisticsProvider, Vehicle, Driver, Delivery,
    DeliveryTracking, DeliveryRoute
)


class LogisticsProviderForm(forms.ModelForm):
    """Form for logistics provider registration and editing"""

    class Meta:
        model = LogisticsProvider
        fields = [
            'company_name', 'provider_type', 'contact_person', 'phone', 'email',
            'registration_number', 'tax_id', 'service_counties', 'service_radius_km',
            'vehicle_types', 'total_vehicles', 'refrigerated_available',
            'base_rate_per_km', 'minimum_charge',
            'insurance_provider', 'insurance_policy_number', 'insurance_expiry'
        ]
        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Company Name'
            }),
            'provider_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'contact_person': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'registration_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'tax_id': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'service_counties': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2,
                'placeholder': 'e.g., Nairobi, Kiambu, Machakos'
            }),
            'service_radius_km': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'vehicle_types': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., Van, Truck, Motorcycle'
            }),
            'total_vehicles': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'base_rate_per_km': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01'
            }),
            'minimum_charge': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01'
            }),
            'insurance_provider': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'insurance_policy_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'insurance_expiry': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
        }


class VehicleForm(forms.ModelForm):
    """Form for adding/editing vehicles"""

    class Meta:
        model = Vehicle
        fields = [
            'vehicle_type', 'make_model', 'registration_number', 'year', 'color',
            'max_weight_kg', 'max_volume_cubic_m', 'has_refrigeration', 'has_gps_tracking',
            'status', 'current_location', 'insurance_policy', 'insurance_expiry'
        ]
        widgets = {
            'vehicle_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'make_model': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., Toyota Hilux'
            }),
            'registration_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., KAA 123B'
            }),
            'year': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'color': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'max_weight_kg': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01'
            }),
            'max_volume_cubic_m': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01'
            }),
            'status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'current_location': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'insurance_policy': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'insurance_expiry': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
        }


class DriverForm(forms.ModelForm):
    """Form for adding/editing drivers"""

    class Meta:
        model = Driver
        fields = [
            'first_name', 'last_name', 'phone', 'email', 'id_number',
            'drivers_license_number', 'license_expiry', 'license_categories',
            'assigned_vehicle', 'status',
            'emergency_contact_name', 'emergency_contact_phone'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'id_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'drivers_license_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'license_expiry': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
            'license_categories': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., B, C, CE'
            }),
            'assigned_vehicle': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'emergency_contact_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'emergency_contact_phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
        }


class DeliveryForm(forms.ModelForm):
    """Form for creating deliveries"""

    class Meta:
        model = Delivery
        fields = [
            'sender_name', 'sender_phone', 'pickup_address',
            'recipient_name', 'recipient_phone', 'delivery_address',
            'delivery_type', 'package_description', 'estimated_weight_kg',
            'requires_refrigeration', 'fragile', 'special_instructions',
            'scheduled_delivery_date'
        ]
        widgets = {
            'sender_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'sender_phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'pickup_address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'recipient_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'recipient_phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'delivery_address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'delivery_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'package_description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'estimated_weight_kg': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01'
            }),
            'special_instructions': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
            'scheduled_delivery_date': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
        }


class DeliveryTrackingForm(forms.ModelForm):
    """Form for updating delivery tracking"""

    class Meta:
        model = DeliveryTracking
        fields = ['status', 'location', 'notes']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'location': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
        }


class DeliveryRouteForm(forms.ModelForm):
    """Form for creating delivery routes"""

    class Meta:
        model = DeliveryRoute
        fields = [
            'driver', 'vehicle', 'route_name', 'route_date',
            'start_location', 'end_location', 'notes'
        ]
        widgets = {
            'driver': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'vehicle': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'route_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'route_date': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
            'start_location': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'end_location': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
        }


class DeliveryRequestForm(forms.ModelForm):
    """Simplified form for customers to request deliveries"""

    class Meta:
        model = Delivery
        fields = [
            'sender_name', 'sender_phone', 'pickup_address',
            'recipient_name', 'recipient_phone', 'delivery_address',
            'package_description', 'estimated_weight_kg',
            'delivery_type', 'scheduled_delivery_date', 'special_instructions'
        ]
        widgets = {
            'sender_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'sender_phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'pickup_address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'recipient_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'recipient_phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'delivery_address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'package_description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
            'estimated_weight_kg': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01'
            }),
            'delivery_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'scheduled_delivery_date': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
            'special_instructions': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
        }