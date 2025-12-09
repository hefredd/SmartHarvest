from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Product, ProductImage
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .forms import ProductForm, ProductImageForm
from django.utils.text import slugify
from django.forms import modelformset_factory
from django_daraja.mpesa.core import MpesaClient
from django.conf import settings

# Create your views here.

class HomePageView(ListView):
    model = Product
    template_name = 'home.html'
    context_object_name = 'products'
    total_products = Product.objects.filter(available=True).count()
    queryset = Product.objects.filter(available=True)[:8]

class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    queryset = Product.objects.filter(available=True)
    paginate_by = 10

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'
    slug_url_kwarg = 'slug'

@require_POST
@login_required
def add_to_cart(request, product_id):
    if not request.htmx:
        return HttpResponseBadRequest("HTMX required")
    # Simple session-based cart for MVP
    product = get_object_or_404(Product, id=product_id)
    if product.in_stock <= 1:
        return JsonResponse({'status': 'error', 'message': 'Product is out of stock'}, status=400)

    cart = request.session.get('cart', {})
    current_quantity = cart.get(product_id, 0)
    new_quantity = current_quantity + 1
    if new_quantity > product.in_stock:
        return JsonResponse({'status': 'error', 'message': 'Max stock reached'}, status=400)

    cart[str(product_id)] = new_quantity
    request.session['cart'] = cart
    request.session.modified = True

    total_count = sum(cart.values())
    return JsonResponse({'status': 'added', 'total_count': total_count, 'product_quantity': new_quantity}, status=200)

def farmer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if not hasattr(request.user, "vendor_profile"):
            return redirect("home")
        return view_func(request, *args, **kwargs)
    return wrapper

@login_required
@farmer_required
def farmer_dashboard(request):
    products = Product.objects.filter(farmer=request.user)
    return render(request, "vendors/farmer_dashboard.html", {"products": products})

@login_required
@farmer_required
def add_product(request):
    ImageFormSet = modelformset_factory(ProductImage, form=ProductImageForm, extra=3)

    if request.method == "POST":
        form = ProductForm(request.POST)
        formset = ImageFormSet(request.POST, request.FILES, queryset=ProductImage.objects.none())

        if form.is_valid() and formset.is_valid():
            product = form.save(commit=False)
            product.farmer = request.user
            product.slug = slugify(product.name)
            product.save()

            for image_form in formset:
                if image_form.cleaned_data:
                    image = image_form.save(commit=False)
                    image.product = product
                    image.save()

            return redirect("farmer_dashboard")
    else:
        form = ProductForm()
        formset = ImageFormSet(queryset=ProductImage.objects.none())

    return render(request, "products/add_product.html", {
        "form": form,
        "formset": formset,
    })

@login_required
@farmer_required
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk, farmer=request.user)

    ImageFormSet = modelformset_factory(ProductImage, form=ProductImageForm, extra=1)

    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        formset = ImageFormSet(request.POST, request.FILES, queryset=product.images.all())

        if form.is_valid() and formset.is_valid():
            form.save()

            for image_form in formset:
                if image_form.cleaned_data:
                    img = image_form.save(commit=False)
                    img.product = product
                    img.save()

            return redirect("farmer_dashboard")
    else:
        form = ProductForm(instance=product)
        formset = ImageFormSet(queryset=product.images.all())

    return render(request, "products/edit_product.html", {
        "form": form,
        "formset": formset,
        "product": product
    })

@login_required
@farmer_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk, farmer=request.user)

    if request.method == "POST":
        product.delete()
        return redirect("farmer_dashboard")

    return render(request, "products/delete_product.html", {"product": product})

def mpesa_pay(request):
    if request.method == "POST":
        print("--MPESA ENVIRONMENT VALUE IS:", settings.MPESA_ENVIRONMENT)
        phone = request.POST.get("phone")
        amount = int(request.POST.get("amount"))

        client = MpesaClient()

        account_ref = "Fredd"
        desc = "agri payment"

        callback_url = "https://callback.com/url"

        response = client.stk_push(phone, amount, account_ref, desc, callback_url)
        return render(request, "products/payform.html", {"message":"STK Push sent!"})
    return render(request, "products/payform.html")