from products.models import Product
def global_stats(request):
    total_products = Product.objects.count()
    total_farmers = Product.objects.values('farmer').distinct().count()
    return {'total_products': total_products, 'total_farmers': total_farmers}