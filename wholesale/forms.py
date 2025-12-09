from django import forms
from django.forms import inlineformset_factory
from .models import (
    WholesaleBuyer, WholesaleProduct, PriceTier,
    QuoteRequest, WholesaleOrder, WholesaleOrderItem
)


class WholesaleBuyerRegistrationForm(forms.ModelForm):
    """Form for new wholesale buyer registration"""

    class Meta:
        model = WholesaleBuyer
        fields = [
            'business_name', 'business_type', 'tax_id',
            'contact_person', 'phone', 'email',
            'address', 'city', 'county', 'postal_code',
            'years_in_business', 'average_order_value', 'preferred_payment_terms',
            'verification_documents', 'preferred_delivery_days', 'minimum_order_frequency'
        ]
        widgets = {
            'business_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Your Business Name'
            }),
            'business_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'tax_id': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Tax ID / Business Registration Number'
            }),
            'contact_person': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Contact Person Name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': '+254...'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'business@example.com'
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3,
                'placeholder': 'Street address'
            }),
            'city': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'county': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'postal_code': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'years_in_business': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'average_order_value': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Expected average order value (Ksh)'
            }),
            'preferred_payment_terms': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., Net 30, COD'
            }),
            'preferred_delivery_days': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., Monday, Wednesday, Friday'
            }),
            'minimum_order_frequency': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., Weekly, Bi-weekly, Monthly'
            }),
        }


class WholesaleBuyerProfileForm(forms.ModelForm):
    """Form for editing buyer profile"""

    class Meta:
        model = WholesaleBuyer
        fields = [
            'business_name', 'business_type', 'contact_person', 'phone', 'email',
            'address', 'city', 'county', 'postal_code',
            'years_in_business', 'average_order_value', 'preferred_payment_terms',
            'preferred_delivery_days', 'minimum_order_frequency'
        ]
        widgets = {
            'business_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'business_type': forms.Select(attrs={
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
            'address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'city': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'county': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'postal_code': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'years_in_business': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'average_order_value': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'preferred_payment_terms': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'preferred_delivery_days': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'minimum_order_frequency': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
        }


class WholesaleProductForm(forms.ModelForm):
    """Form for adding/editing wholesale products"""

    class Meta:
        model = WholesaleProduct
        fields = [
            'name', 'slug', 'description', 'category', 'variety', 'grade',
            'organic_certified', 'fair_trade', 'certifications',
            'available', 'minimum_order_quantity', 'minimum_order_unit',
            'max_order_quantity', 'current_stock', 'lead_time_days',
            'packaging_options'
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'slug': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 4
            }),
            'category': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'variety': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'grade': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'certifications': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
            'minimum_order_quantity': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'minimum_order_unit': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'max_order_quantity': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'current_stock': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'lead_time_days': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'packaging_options': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
        }


class PriceTierForm(forms.ModelForm):
    """Form for individual price tier"""

    class Meta:
        model = PriceTier
        fields = ['min_quantity', 'price_per_unit']
        widgets = {
            'min_quantity': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Minimum quantity'
            }),
            'price_per_unit': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'Price per unit (Ksh)',
                'step': '0.01'
            }),
        }


# Formset for managing multiple price tiers
PriceTierFormSet = inlineformset_factory(
    WholesaleProduct,
    PriceTier,
    form=PriceTierForm,
    extra=3,
    min_num=1,
    validate_min=True,
    can_delete=True
)


class QuoteRequestForm(forms.ModelForm):
    """Form for requesting a quote"""

    class Meta:
        model = QuoteRequest
        fields = [
            'farmer', 'product_name', 'quantity', 'unit',
            'quality_requirements', 'delivery_date', 'delivery_location',
            'recurring_order', 'frequency', 'additional_notes'
        ]
        widgets = {
            'farmer': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'product_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'What product do you need?'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'unit': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'kg, tons, bags, etc.'
            }),
            'quality_requirements': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3,
                'placeholder': 'Specify grade, size, organic requirements, etc.'
            }),
            'delivery_date': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
            'delivery_location': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'frequency': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'placeholder': 'e.g., Weekly, Monthly'
            }),
            'additional_notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
        }


class QuoteResponseForm(forms.ModelForm):
    """Form for farmers to respond to quote requests"""

    class Meta:
        model = QuoteRequest
        fields = ['status', 'quoted_price', 'farmer_notes', 'quote_valid_until']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'quoted_price': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'step': '0.01',
                'placeholder': 'Price per unit (Ksh)'
            }),
            'farmer_notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 4,
                'placeholder': 'Any notes or conditions for this quote'
            }),
            'quote_valid_until': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
        }


class WholesaleOrderForm(forms.ModelForm):
    """Form for creating wholesale orders"""

    class Meta:
        model = WholesaleOrder
        fields = [
            'farmer', 'delivery_address', 'delivery_date',
            'delivery_notes', 'payment_terms', 'buyer_notes'
        ]
        widgets = {
            'farmer': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'delivery_address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 3
            }),
            'delivery_date': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'type': 'date'
            }),
            'delivery_notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
            'payment_terms': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500'
            }),
            'buyer_notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-600 rounded-lg bg-gray-900 text-gray-100 focus:ring-emerald-500 focus:border-emerald-500',
                'rows': 2
            }),
        }