from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True)  # lucide icon name
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    UNIT_CHOICES = [
        ('lb', 'per lb'),
        ('kg', 'per kg'),
        ('dz', 'per dozen'),
        ('bag', 'per bag'),
        ('unit', 'per unit'),
    ]

    farmer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='kg')
    stock_quantity = models.PositiveIntegerField(default=0)
    available = models.BooleanField(default=True)
    in_stock = models.BooleanField(default=True)
    organic = models.BooleanField(default=False)
    fair_trade = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    harvest_date = models.DateField(null=True, blank=True)

    def get_primary_image(self):
        primary = self.images.filter(is_primary=True).first()
        return primary if primary else self.images.first()

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'slug': self.slug})


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')
    caption = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        ordering =['-is_primary', 'id']