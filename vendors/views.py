from django.shortcuts import render
from django.views.generic import ListView, DetailView
from accounts.models import VendorProfile
from products.models import Product

# Create your views here.

class VendorListView(ListView):
    model = VendorProfile
    template_name = 'vendors/vendor_list.html'
    context_object_name = 'vendors'
    # queryset = VendorProfile.objects.filter(user__is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_farmers'] = Product.objects.values('farmer').distinct().count()
        return context

class VendorDetailView(DetailView):
    model = VendorProfile
    template_name = 'vendors/vendors_detail.html'
    context_object_name = 'vendor'

    def get_context_data(self, **kwargs):
        context = super(VendorDetailView, self).get_context_data(**kwargs)
        vendor = self.get_object()
        vendor_user = vendor.user

        context['products'] = Product.objects.filter(farmer=vendor_user, available=True).order_by('-created_at')
        return context

def farmer_dashboard(request):
    return render(request, 'vendors/farmer_dashboard.html')
