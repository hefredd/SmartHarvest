from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class WholesaleBuyer(models.Model):
    """Business buyer profile for wholesale purchases"""
    BUYER_TYPE_CHOICES = [
        ('restaurant', 'Restaurant'),
        ('retailer', 'Retailer'),
        ('distributor', 'Distributor'),
        ('processor', 'Food Processor'),
        ('exporter', 'Exporter'),
        ('other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='wholesale_buyer')
    business_name = models.CharField(max_length=255)
    business_type = models.CharField(max_length=50, choices=BUYER_TYPE_CHOICES)
    tax_id = models.CharField(max_length=100, blank=True, help_text="Tax ID or Business Registration Number")

    # Contact Information
    contact_person = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()

    # Business Address
    address = models.TextField()
    city = models.CharField(max_length=100)
    county = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20, blank=True)

    # Business Details
    years_in_business = models.PositiveIntegerField(null=True, blank=True)
    average_order_value = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    preferred_payment_terms = models.CharField(max_length=100, blank=True, help_text="e.g., Net 30, COD")

    # Verification
    is_verified = models.BooleanField(default=False)
    verification_documents = models.FileField(upload_to='wholesale/verification/', blank=True, null=True)
    verified_date = models.DateTimeField(null=True, blank=True)

    # Preferences
    preferred_delivery_days = models.CharField(max_length=255, blank=True, help_text="e.g., Monday, Wednesday, Friday")
    minimum_order_frequency = models.CharField(max_length=100, blank=True, help_text="e.g., Weekly, Bi-weekly, Monthly")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Wholesale Buyer"
        verbose_name_plural = "Wholesale Buyers"

    def __str__(self):
        return f"{self.business_name} ({self.get_business_type_display()})"


class WholesaleProduct(models.Model):
    """Products available for wholesale with bulk pricing"""
    # Link to retail product (if same product offered both retail and wholesale)
    retail_product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='wholesale_variant',
                                       null=True, blank=True)

    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wholesale_products')
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField()

    # Product Details
    category = models.CharField(max_length=100)
    variety = models.CharField(max_length=100, blank=True)
    grade = models.CharField(max_length=50, blank=True, help_text="e.g., Grade A, Premium, Standard")

    # Certifications
    organic_certified = models.BooleanField(default=False)
    fair_trade = models.BooleanField(default=False)
    certifications = models.TextField(blank=True, help_text="Other certifications, comma-separated")

    # Availability
    available = models.BooleanField(default=True)
    minimum_order_quantity = models.DecimalField(max_digits=10, decimal_places=2,
                                                 validators=[MinValueValidator(Decimal('0.01'))])
    minimum_order_unit = models.CharField(max_length=20, default='kg')

    max_order_quantity = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True,
                                             help_text="Maximum quantity available per order")
    current_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Lead time
    lead_time_days = models.PositiveIntegerField(default=3, help_text="Days needed to prepare order")

    # Packaging
    packaging_options = models.TextField(blank=True, help_text="e.g., Bulk bags, Crates, Pallets")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Wholesale Product"
        verbose_name_plural = "Wholesale Products"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} (Wholesale)"

    def get_base_price(self):
        """Get the lowest price tier"""
        price_tier = self.price_tiers.order_by('min_quantity').first()
        return price_tier.price_per_unit if price_tier else None

    def get_price_for_quantity(self, quantity):
        """Calculate price based on quantity ordered"""
        applicable_tier = self.price_tiers.filter(
            min_quantity__lte=quantity
        ).order_by('-min_quantity').first()

        if applicable_tier:
            return applicable_tier.price_per_unit
        return self.get_base_price()


class PriceTier(models.Model):
    """Tiered pricing based on order quantity"""
    product = models.ForeignKey(WholesaleProduct, on_delete=models.CASCADE, related_name='price_tiers')
    min_quantity = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2,
                                         validators=[MinValueValidator(Decimal('0.01'))])

    class Meta:
        verbose_name = "Price Tier"
        verbose_name_plural = "Price Tiers"
        ordering = ['min_quantity']
        unique_together = ['product', 'min_quantity']

    def __str__(self):
        return f"{self.product.name}: {self.min_quantity}+ @ Ksh{self.price_per_unit}"

    def calculate_savings_percentage(self):
        """Calculate savings compared to base price"""
        base_price = self.product.get_base_price()
        if base_price and base_price > self.price_per_unit:
            savings = ((base_price - self.price_per_unit) / base_price) * 100
            return round(savings, 1)
        return 0


class WholesaleProductImage(models.Model):
    """Images for wholesale products"""
    product = models.ForeignKey(WholesaleProduct, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='wholesale/products/')
    alt_text = models.CharField(max_length=255, blank=True)
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Wholesale Product Image"
        verbose_name_plural = "Wholesale Product Images"
        ordering = ['-is_primary', 'created_at']

    def __str__(self):
        return f"Image for {self.product.name}"


class QuoteRequest(models.Model):
    """Custom quote requests from buyers"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewing', 'Under Review'),
        ('quoted', 'Quote Sent'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
        ('expired', 'Expired'),
    ]

    buyer = models.ForeignKey(WholesaleBuyer, on_delete=models.CASCADE, related_name='quote_requests')
    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_quote_requests')
    product = models.ForeignKey(WholesaleProduct, on_delete=models.CASCADE, related_name='quote_requests', null=True,
                                blank=True)

    # Request Details
    product_name = models.CharField(max_length=255, help_text="What product are you looking for?")
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='kg')

    # Additional Requirements
    quality_requirements = models.TextField(blank=True, help_text="Grade, size, organic, etc.")
    delivery_date = models.DateField(null=True, blank=True)
    delivery_location = models.CharField(max_length=255, blank=True)

    recurring_order = models.BooleanField(default=False)
    frequency = models.CharField(max_length=100, blank=True, help_text="e.g., Weekly, Monthly")

    additional_notes = models.TextField(blank=True)

    # Response from Farmer
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    quoted_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    farmer_notes = models.TextField(blank=True)
    quote_valid_until = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Quote Request"
        verbose_name_plural = "Quote Requests"
        ordering = ['-created_at']

    def __str__(self):
        return f"Quote Request: {self.product_name} by {self.buyer.business_name}"


class WholesaleOrder(models.Model):
    """Wholesale orders"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('ready', 'Ready for Pickup/Delivery'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('partial', 'Partial Payment'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue'),
    ]

    order_number = models.CharField(max_length=50, unique=True, editable=False)
    buyer = models.ForeignKey(WholesaleBuyer, on_delete=models.CASCADE, related_name='orders')
    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wholesale_orders')

    # Quote reference (if order originated from quote)
    quote_request = models.ForeignKey(QuoteRequest, on_delete=models.SET_NULL, null=True, blank=True,
                                      related_name='orders')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')

    # Pricing
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # Delivery
    delivery_address = models.TextField()
    delivery_date = models.DateField(null=True, blank=True)
    delivery_notes = models.TextField(blank=True)

    # Payment Terms
    payment_terms = models.CharField(max_length=100, blank=True, help_text="e.g., Net 30, COD")
    payment_due_date = models.DateField(null=True, blank=True)

    # Notes
    buyer_notes = models.TextField(blank=True)
    farmer_notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Wholesale Order"
        verbose_name_plural = "Wholesale Orders"
        ordering = ['-created_at']

    def __str__(self):
        return f"Order {self.order_number} - {self.buyer.business_name}"

    def save(self, *args, **kwargs):
        if not self.order_number:
            # Generate unique order number
            import uuid
            self.order_number = f"WS-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def calculate_total(self):
        """Calculate order total from line items"""
        self.subtotal = sum(item.line_total for item in self.items.all())
        self.total_amount = self.subtotal + self.delivery_fee + self.tax_amount
        self.save()


class WholesaleOrderItem(models.Model):
    """Line items in wholesale orders"""
    order = models.ForeignKey(WholesaleOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(WholesaleProduct, on_delete=models.CASCADE)

    quantity = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    unit = models.CharField(max_length=20)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    line_total = models.DecimalField(max_digits=12, decimal_places=2)

    # Product snapshot (in case product details change)
    product_name = models.CharField(max_length=255)
    product_description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Wholesale Order Item"
        verbose_name_plural = "Wholesale Order Items"

    def __str__(self):
        return f"{self.product_name} x {self.quantity} {self.unit}"

    def save(self, *args, **kwargs):
        # Calculate line total
        self.line_total = self.quantity * self.unit_price

        # Save product snapshot
        if not self.product_name:
            self.product_name = self.product.name
            self.product_description = self.product.description

        super().save(*args, **kwargs)

        # Recalculate order total
        self.order.calculate_total()


class Contract(models.Model):
    """Long-term supply contracts between buyers and farmers"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('terminated', 'Terminated'),
    ]

    contract_number = models.CharField(max_length=50, unique=True, editable=False)
    buyer = models.ForeignKey(WholesaleBuyer, on_delete=models.CASCADE, related_name='contracts')
    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='supply_contracts')
    product = models.ForeignKey(WholesaleProduct, on_delete=models.CASCADE, related_name='contracts')

    # Contract Terms
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    start_date = models.DateField()
    end_date = models.DateField()

    quantity_per_delivery = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, default='kg')
    delivery_frequency = models.CharField(max_length=100, help_text="e.g., Weekly, Bi-weekly, Monthly")

    agreed_price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    total_contract_value = models.DecimalField(max_digits=12, decimal_places=2)

    # Payment Terms
    payment_terms = models.CharField(max_length=100)
    payment_method = models.CharField(max_length=100, blank=True)

    # Additional Terms
    quality_standards = models.TextField(blank=True)
    delivery_location = models.TextField()
    penalty_clauses = models.TextField(blank=True)
    additional_terms = models.TextField(blank=True)

    # Documents
    contract_document = models.FileField(upload_to='wholesale/contracts/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    signed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Supply Contract"
        verbose_name_plural = "Supply Contracts"
        ordering = ['-created_at']

    def __str__(self):
        return f"Contract {self.contract_number}: {self.buyer.business_name} - {self.farmer.username}"

    def save(self, *args, **kwargs):
        if not self.contract_number:
            # Generate unique contract number
            import uuid
            self.contract_number = f"CT-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
