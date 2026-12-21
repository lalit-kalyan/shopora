from django.urls import path
from . import views

urlpatterns = [
    path('become-vendor/', views.become_vendor, name='become_vendor'),
    path('pending/', views.vendor_pending, name='vendor_pending'),
    path('dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('products/', views.vendor_products, name='vendor_products'),
    path('orders/', views.vendor_orders, name='vendor_orders'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/<int:product_id>/edit/', views.edit_product, name='edit_product'),
    path('products/<int:product_id>/delete/', views.delete_product, name='delete_product'),
    path('orders/<int:item_id>/update-status/', views.update_order_status, name='update_order_status'),
    path('settings/', views.store_settings, name='store_settings'),
    path('products/<int:product_id>/variants/', views.product_variants, name='product_variants'),
    path('products/<int:product_id>/variants/add/', views.add_variant, name='add_variant'),
    path('variants/<int:variant_id>/edit/', views.edit_variant, name='edit_variant'),
    path('variants/<int:variant_id>/delete/', views.delete_variant, name='delete_variant'),
    path('store/<slug:slug>/', views.vendor_store, name='vendor_store'),
]