from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import VendorProfile, ConsumerProfile

# Register your models here.

class VendorProfileInline(admin.StackedInline):
    model = VendorProfile
    can_delete = False
    verbose_name = "Vendor Profile"
    verbose_name_plural = "Vendor Profile"

class ConsumerProfileInline(admin.StackedInline):
    model = ConsumerProfile
    can_delete = False
    verbose_name = "Consumer Profile"
    verbose_name_plural = "Consumer Profile"

class UserAdmin(BaseUserAdmin):
    inlines = (VendorProfileInline, ConsumerProfileInline)

    def get_inlines(self, request, obj=None):
        if obj is None:
            return []
        return super().get_inlines(request, obj)

admin.site.unregister(User)
admin.site.register(User, UserAdmin)

