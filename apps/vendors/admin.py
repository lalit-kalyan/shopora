from django.contrib import admin
from .models import Vendor

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ['store_name', 'user', 'status', 'commission_rate', 'is_active', 'created_at']
    list_filter = ['status', 'is_active', 'created_at']
    search_fields = ['store_name', 'user__username', 'user__email', 'phone']
    list_editable = ['status', 'is_active', 'commission_rate']
    prepopulated_fields = {'slug': ('store_name',)}
    readonly_fields = ['created_at', 'updated_at']
