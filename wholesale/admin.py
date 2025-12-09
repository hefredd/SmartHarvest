from django.contrib import admin
from .models import (
    WholesaleBuyer, WholesaleProduct, PriceTier,
    WholesaleProductImage, QuoteRequest, WholesaleOrder,
    WholesaleOrderItem, Contract
)


@admin.register(WholesaleBuyer)
class WholesaleBuyerAdmin(admin.ModelAdmin):
    list_display = ['business_name', 'business_type', 'contact_person', 'email', 'is_verified', 'created_at']
    list_filter = ['business_type', 'is_verified', 'created_at']
    search_fields = ['business_name', 'contact_person', 'email', 'tax_id']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Business Information', {
            'fields': ('user', 'business_name', 'business_type', 'tax_id')
        }),
        ('Contact Details', {
            'fields': ('contact_person', 'phone', 'email')
        }),
        ('Address', {
            'fields': ('address', 'city', 'county', 'postal_code')
        }),
        ('Business Details', {
            'fields': ('years_in_business', 'average_order_value', 'preferred_payment_terms')
        }),
        ('Verification', {
            'fields': ('is_verified', 'verification_documents', 'verified_date')
        }),
        ('Preferences', {
            'fields': ('preferred_delivery_days', 'minimum_order_frequency')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class PriceTierInline(admin.TabularInline):
    model = PriceTier
    extra = 1
    min_num = 1


class WholesaleProductImageInline(admin.TabularInline):
    model = WholesaleProductImage
    extra = 1


@admin.register(WholesaleProduct)
class WholesaleProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'farmer', 'category', 'minimum_order_quantity', 'available', 'created_at']
    list_filter = ['available', 'organic_certified', 'fair_trade', 'category', 'created_at']
    search_fields = ['name', 'description', 'category', 'farmer__username']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at']
    inlines = [PriceTierInline, WholesaleProductImageInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('farmer', 'name', 'slug', 'description', 'retail_product')
        }),
        ('Product Details', {
            'fields': ('category', 'variety', 'grade')
        }),
        ('Certifications', {
            'fields': ('organic_certified', 'fair_trade', 'certifications')
        }),
        ('Availability', {
            'fields': ('available', 'minimum_order_quantity', 'minimum_order_unit',
                       'max_order_quantity', 'current_stock', 'lead_time_days')
        }),
        ('Packaging', {
            'fields': ('packaging_options',)
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PriceTier)
class PriceTierAdmin(admin.ModelAdmin):
    list_display = ['product', 'min_quantity', 'price_per_unit', 'calculate_savings_percentage']
    list_filter = ['product__category']
    search_fields = ['product__name']


@admin.register(WholesaleProductImage)
class WholesaleProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'is_primary', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['product__name', 'alt_text']


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'buyer', 'farmer', 'quantity', 'status', 'created_at']
    list_filter = ['status', 'recurring_order', 'created_at']
    search_fields = ['product_name', 'buyer__business_name', 'farmer__username']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Request Information', {
            'fields': ('buyer', 'farmer', 'product', 'product_name')
        }),
        ('Quantity Details', {
            'fields': ('quantity', 'unit')
        }),
        ('Requirements', {
            'fields': ('quality_requirements', 'delivery_date', 'delivery_location',
                       'recurring_order', 'frequency', 'additional_notes')
        }),
        ('Farmer Response', {
            'fields': ('status', 'quoted_price', 'farmer_notes', 'quote_valid_until')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class WholesaleOrderItemInline(admin.TabularInline):
    model = WholesaleOrderItem
    extra = 1
    readonly_fields = ['line_total']


@admin.register(WholesaleOrder)
class WholesaleOrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'buyer', 'farmer', 'total_amount', 'status', 'payment_status', 'created_at']
    list_filter = ['status', 'payment_status', 'created_at']
    search_fields = ['order_number', 'buyer__business_name', 'farmer__username']
    readonly_fields = ['order_number', 'subtotal', 'total_amount', 'created_at', 'updated_at']
    inlines = [WholesaleOrderItemInline]

    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'buyer', 'farmer', 'quote_request')
        }),
        ('Status', {
            'fields': ('status', 'payment_status')
        }),
        ('Pricing', {
            'fields': ('subtotal', 'delivery_fee', 'tax_amount', 'total_amount')
        }),
        ('Delivery', {
            'fields': ('delivery_address', 'delivery_date', 'delivery_notes')
        }),
        ('Payment', {
            'fields': ('payment_terms', 'payment_due_date')
        }),
        ('Notes', {
            'fields': ('buyer_notes', 'farmer_notes')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at', 'completed_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(WholesaleOrderItem)
class WholesaleOrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product_name', 'quantity', 'unit_price', 'line_total']
    search_fields = ['product_name', 'order__order_number']
    readonly_fields = ['line_total']


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ['contract_number', 'buyer', 'farmer', 'product', 'status', 'start_date', 'end_date']
    list_filter = ['status', 'start_date', 'end_date']
    search_fields = ['contract_number', 'buyer__business_name', 'farmer__username', 'product__name']
    readonly_fields = ['contract_number', 'created_at', 'updated_at']

    fieldsets = (
        ('Contract Information', {
            'fields': ('contract_number', 'buyer', 'farmer', 'product', 'status')
        }),
        ('Contract Period', {
            'fields': ('start_date', 'end_date', 'signed_at')
        }),
        ('Delivery Terms', {
            'fields': ('quantity_per_delivery', 'unit', 'delivery_frequency', 'delivery_location')
        }),
        ('Financial Terms', {
            'fields': ('agreed_price_per_unit', 'total_contract_value', 'payment_terms', 'payment_method')
        }),
        ('Additional Terms', {
            'fields': ('quality_standards', 'penalty_clauses', 'additional_terms')
        }),
        ('Documents', {
            'fields': ('contract_document',)
        }),
        ('System', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
