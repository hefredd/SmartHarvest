from django import forms
from .models import Product, ProductImage
from django.utils.text import slugify

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "category", "name", "description", "price", "unit",
            "stock_quantity", "available", "in_stock",
            "organic", "fair_trade", "harvest_date"
        ]

    def save(self, commit=True):
        instance = super().save(commit=False)

        # Auto-generate slug:
        if not instance.slug:
            instance.slug = slugify(instance.name)

        if commit:
            instance.save()
        return instance


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ["image", "caption", "is_primary"]
