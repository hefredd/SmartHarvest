from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count
from django.utils import timezone
from .models import (
    WholesaleBuyer, WholesaleProduct, PriceTier,
    QuoteRequest, WholesaleOrder, WholesaleOrderItem, Contract
)
from .forms import (
    WholesaleBuyerRegistrationForm, WholesaleBuyerProfileForm,
    QuoteRequestForm, WholesaleProductForm, PriceTierFormSet,
    QuoteResponseForm, WholesaleOrderForm
)

def wholesale_home(request):
    """Wholesale landing page"""
    featured_products = WholesaleProduct.objects.filter(available=True)[:6]
    total_farmers = WholesaleProduct.objects.values('farmer').distinct().count()
    total_products = WholesaleProduct.objects.filter(available=True).count()

    context = {
        'featured_products': featured_products,
        'total_farmers': total_farmers,
        'total_products': total_products,
    }
    return render(request, 'wholesale/wholesale_home.html', context)


def product_list(request):
    """List all wholesale products with filtering"""
    products = WholesaleProduct.objects.filter(available=True).prefetch_related('price_tiers', 'images')

    # Filters
    category = request.GET.get('category')
    organic_only = request.GET.get('organic')
    min_quantity = request.GET.get('min_quantity')
    search = request.GET.get('search')

    if category:
        products = products.filter(category__iexact=category)

    if organic_only:
        products = products.filter(organic_certified=True)

    if min_quantity:
        products = products.filter(minimum_order_quantity__lte=min_quantity)

    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(description__icontains=search) |
            Q(category__icontains=search)
        )

    # Get all categories for filter
    categories = WholesaleProduct.objects.values_list('category', flat=True).distinct()

    context = {
        'products': products,
        'categories': categories,
        'current_category': category,
    }
    return render(request, 'wholesale/product_list.html', context)


def product_detail(request, slug):
    """Detailed view of a wholesale product"""
    product = get_object_or_404(
        WholesaleProduct.objects.prefetch_related('price_tiers', 'images'),
        slug=slug
    )

    # Get related products from same farmer
    related_products = WholesaleProduct.objects.filter(
        farmer=product.farmer,
        available=True
    ).exclude(id=product.id)[:3]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'wholesale/product_detail.html', context)


# ============================================================================
# BUYER VIEWS
# ============================================================================

def buyer_register(request):
    """Register as a wholesale buyer"""
    if request.method == 'POST':
        form = WholesaleBuyerRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            buyer = form.save(commit=False)
            buyer.user = request.user
            buyer.save()
            messages.success(request, 'Your wholesale buyer account has been created! Pending verification.')
            return redirect('wholesale:buyer_profile')
    else:
        form = WholesaleBuyerRegistrationForm()

    return render(request, 'wholesale/buyer_register.html', {'form': form})


@login_required
def buyer_profile(request):
    """View buyer profile and stats"""
    try:
        buyer = request.user.wholesale_buyer
    except WholesaleBuyer.DoesNotExist:
        messages.info(request, 'Please register as a wholesale buyer first.')
        return redirect('wholesale:buyer_register')

    # Get buyer statistics
    total_orders = buyer.orders.count()
    total_spent = buyer.orders.filter(payment_status='paid').aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    recent_orders = buyer.orders.all()[:5]
    active_quotes = buyer.quote_requests.filter(status__in=['pending', 'reviewing', 'quoted'])

    context = {
        'buyer': buyer,
        'total_orders': total_orders,
        'total_spent': total_spent,
        'recent_orders': recent_orders,
        'active_quotes': active_quotes,
    }
    return render(request, 'wholesale/buyer_profile.html', context)


@login_required
def buyer_profile_edit(request):
    """Edit buyer profile"""
    try:
        buyer = request.user.wholesale_buyer
    except WholesaleBuyer.DoesNotExist:
        messages.error(request, 'Buyer profile not found.')
        return redirect('wholesale:buyer_register')

    if request.method == 'POST':
        form = WholesaleBuyerProfileForm(request.POST, request.FILES, instance=buyer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('wholesale:buyer_profile')
    else:
        form = WholesaleBuyerProfileForm(instance=buyer)

    return render(request, 'wholesale/buyer_profile_edit.html', {'form': form})


# ============================================================================
# QUOTE REQUEST VIEWS
# ============================================================================

@login_required
def quote_request_create(request, product_id=None):
    """Create a new quote request"""
    try:
        buyer = request.user.wholesale_buyer
    except WholesaleBuyer.DoesNotExist:
        messages.error(request, 'Please register as a wholesale buyer first.')
        return redirect('wholesale:buyer_register')

    product = None
    if product_id:
        product = get_object_or_404(WholesaleProduct, id=product_id)

    if request.method == 'POST':
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            quote = form.save(commit=False)
            quote.buyer = buyer
            if product:
                quote.product = product
                quote.farmer = product.farmer
                quote.product_name = product.name
            quote.save()
            messages.success(request, 'Quote request submitted successfully!')
            return redirect('wholesale:quote_request_detail', pk=quote.pk)
    else:
        initial = {}
        if product:
            initial = {
                'product_name': product.name,
                'unit': product.minimum_order_unit,
                'quantity': product.minimum_order_quantity,
            }
        form = QuoteRequestForm(initial=initial)

    context = {
        'form': form,
        'product': product,
    }
    return render(request, 'wholesale/quote_request_create.html', context)


@login_required
def quote_request_list(request):
    """List all quote requests for buyer"""
    try:
        buyer = request.user.wholesale_buyer
    except WholesaleBuyer.DoesNotExist:
        messages.error(request, 'Please register as a wholesale buyer first.')
        return redirect('wholesale:buyer_register')

    quotes = buyer.quote_requests.all()

    # Filter by status
    status = request.GET.get('status')
    if status:
        quotes = quotes.filter(status=status)

    context = {
        'quotes': quotes,
        'current_status': status,
    }
    return render(request, 'wholesale/quote_request_list.html', context)


@login_required
def quote_request_detail(request, pk):
    """View a specific quote request"""
    quote = get_object_or_404(QuoteRequest, pk=pk)

    # Check permissions
    if hasattr(request.user, 'wholesale_buyer'):
        if quote.buyer != request.user.wholesale_buyer:
            messages.error(request, 'You do not have permission to view this quote.')
            return redirect('wholesale:quote_request_list')
    elif quote.farmer != request.user:
        messages.error(request, 'You do not have permission to view this quote.')
        return redirect('wholesale:vendor_quotes')

    context = {
        'quote': quote,
    }
    return render(request, 'wholesale/quote_request_detail.html', context)


# ============================================================================
# ORDER VIEWS
# ============================================================================

@login_required
def order_list(request):
    """List all orders for buyer"""
    try:
        buyer = request.user.wholesale_buyer
    except WholesaleBuyer.DoesNotExist:
        messages.error(request, 'Please register as a wholesale buyer first.')
        return redirect('wholesale:buyer_register')

    orders = buyer.orders.all()

    # Filter by status
    status = request.GET.get('status')
    if status:
        orders = orders.filter(status=status)

    context = {
        'orders': orders,
        'current_status': status,
    }
    return render(request, 'wholesale/order_list.html', context)


@login_required
def order_detail(request, order_number):
    """View a specific order"""
    order = get_object_or_404(WholesaleOrder, order_number=order_number)

    # Check permissions
    if hasattr(request.user, 'wholesale_buyer'):
        if order.buyer != request.user.wholesale_buyer:
            messages.error(request, 'You do not have permission to view this order.')
            return redirect('wholesale:order_list')
    elif order.farmer != request.user:
        messages.error(request, 'You do not have permission to view this order.')
        return redirect('wholesale:vendor_orders')

    context = {
        'order': order,
    }
    return render(request, 'wholesale/order_detail.html', context)


@login_required
def order_create(request):
    """Create a new wholesale order"""
    try:
        buyer = request.user.wholesale_buyer
    except WholesaleBuyer.DoesNotExist:
        messages.error(request, 'Please register as a wholesale buyer first.')
        return redirect('wholesale:buyer_register')

    if request.method == 'POST':
        form = WholesaleOrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.buyer = buyer
            order.save()
            messages.success(request, f'Order {order.order_number} created successfully!')
            return redirect('wholesale:order_detail', order_number=order.order_number)
    else:
        form = WholesaleOrderForm()

    return render(request, 'wholesale/order_create.html', {'form': form})


# ============================================================================
# VENDOR/FARMER VIEWS
# ============================================================================

@login_required
def vendor_dashboard(request):
    """Dashboard for farmers selling wholesale"""
    # Get vendor statistics
    total_products = WholesaleProduct.objects.filter(farmer=request.user).count()
    total_orders = WholesaleOrder.objects.filter(farmer=request.user).count()
    pending_quotes = QuoteRequest.objects.filter(
        farmer=request.user,
        status__in=['pending', 'reviewing']
    ).count()

    total_revenue = WholesaleOrder.objects.filter(
        farmer=request.user,
        payment_status='paid'
    ).aggregate(total=Sum('total_amount'))['total'] or 0

    recent_orders = WholesaleOrder.objects.filter(farmer=request.user).order_by('-created_at')[:5]
    recent_quotes = QuoteRequest.objects.filter(farmer=request.user).order_by('-created_at')[:5]

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'pending_quotes': pending_quotes,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'recent_quotes': recent_quotes,
    }
    return render(request, 'wholesale/vendor_dashboard.html', context)


@login_required
def vendor_products(request):
    """List farmer's wholesale products"""
    products = WholesaleProduct.objects.filter(farmer=request.user).prefetch_related('price_tiers')

    context = {
        'products': products,
    }
    return render(request, 'wholesale/vendor_products.html', context)


@login_required
def vendor_product_add(request):
    """Add a new wholesale product"""
    if request.method == 'POST':
        form = WholesaleProductForm(request.POST)
        formset = PriceTierFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            product = form.save(commit=False)
            product.farmer = request.user
            product.save()

            # Save price tiers
            formset.instance = product
            formset.save()

            messages.success(request, f'Product "{product.name}" added successfully!')
            return redirect('wholesale:vendor_products')
    else:
        form = WholesaleProductForm()
        formset = PriceTierFormSet()

    context = {
        'form': form,
        'formset': formset,
    }
    return render(request, 'wholesale/vendor_product_form.html', context)


@login_required
def vendor_product_edit(request, pk):
    """Edit a wholesale product"""
    product = get_object_or_404(WholesaleProduct, pk=pk, farmer=request.user)

    if request.method == 'POST':
        form = WholesaleProductForm(request.POST, instance=product)
        formset = PriceTierFormSet(request.POST, instance=product)

        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, f'Product "{product.name}" updated successfully!')
            return redirect('wholesale:vendor_products')
    else:
        form = WholesaleProductForm(instance=product)
        formset = PriceTierFormSet(instance=product)

    context = {
        'form': form,
        'formset': formset,
        'product': product,
    }
    return render(request, 'wholesale/vendor_product_form.html', context)


@login_required
def vendor_quotes(request):
    """List all quote requests received by farmer"""
    quotes = QuoteRequest.objects.filter(farmer=request.user).order_by('-created_at')

    # Filter by status
    status = request.GET.get('status')
    if status:
        quotes = quotes.filter(status=status)

    context = {
        'quotes': quotes,
        'current_status': status,
    }
    return render(request, 'wholesale/vendor_quotes.html', context)


@login_required
def vendor_quote_respond(request, pk):
    """Respond to a quote request"""
    quote = get_object_or_404(QuoteRequest, pk=pk, farmer=request.user)

    if request.method == 'POST':
        form = QuoteResponseForm(request.POST, instance=quote)
        if form.is_valid():
            form.save()
            messages.success(request, 'Quote response sent successfully!')
            return redirect('wholesale:vendor_quotes')
    else:
        form = QuoteResponseForm(instance=quote)

    context = {
        'form': form,
        'quote': quote,
    }
    return render(request, 'wholesale/vendor_quote_respond.html', context)


@login_required
def vendor_orders(request):
    """List all orders received by farmer"""
    orders = WholesaleOrder.objects.filter(farmer=request.user).order_by('-created_at')

    # Filter by status
    status = request.GET.get('status')
    if status:
        orders = orders.filter(status=status)

    context = {
        'orders': orders,
        'current_status': status,
    }
    return render(request, 'wholesale/vendor_orders.html', context)


# ============================================================================
# CONTRACT VIEWS
# ============================================================================

@login_required
def contract_list(request):
    """List all contracts"""
    if hasattr(request.user, 'wholesale_buyer'):
        contracts = Contract.objects.filter(buyer=request.user.wholesale_buyer)
    else:
        contracts = Contract.objects.filter(farmer=request.user)

    context = {
        'contracts': contracts,
    }
    return render(request, 'wholesale/contract_list.html', context)


@login_required
def contract_detail(request, contract_number):
    """View a specific contract"""
    contract = get_object_or_404(Contract, contract_number=contract_number)

    # Check permissions
    if hasattr(request.user, 'wholesale_buyer'):
        if contract.buyer != request.user.wholesale_buyer:
            messages.error(request, 'You do not have permission to view this contract.')
            return redirect('wholesale:contract_list')
    elif contract.farmer != request.user:
        messages.error(request, 'You do not have permission to view this contract.')
        return redirect('wholesale:contract_list')

    context = {
        'contract': contract,
    }
    return render(request, 'wholesale/contract_detail.html', context)