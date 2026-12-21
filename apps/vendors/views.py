from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import VendorRegistrationForm
from .models import Vendor
from apps.products.models import Product, Category
from apps.orders.models import OrderItem
from apps.products.forms import ProductForm
from apps.products.models import Product
from apps.orders.models import OrderItem
from .forms import VendorRegistrationForm
from apps.products.forms import ProductVariantForm
from apps.products.models import ProductVariant


@login_required
def become_vendor(request):
    # Check if already a vendor
    if hasattr(request.user, 'vendor'):
        messages.info(request, 'You are already a vendor!')
        return redirect('vendor_dashboard')
    
    if request.method == 'POST':
        form = VendorRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            vendor = form.save(commit=False)
            vendor.user = request.user
            vendor.save()
            
            # Update user
            request.user.is_vendor = True
            request.user.save()
            
            messages.success(request, 'Vendor application submitted! We will review it soon.')
            return redirect('vendor_pending')
    else:
        form = VendorRegistrationForm()
    
    return render(request, 'vendors/become_vendor.html', {'form': form})


@login_required
def vendor_pending(request):
    return render(request, 'vendors/vendor_pending.html')


@login_required
def vendor_dashboard(request):
    # Placeholder - baad me complete karenge
    if not hasattr(request.user, 'vendor'):
        return redirect('become_vendor')
    
    vendor = request.user.vendor
    return render(request, 'vendors/dashboard.html', {'vendor': vendor})



def vendor_required(view_func):
    """Decorator to check if user is an approved vendor"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not hasattr(request.user, 'vendor'):
            messages.warning(request, 'Please register as a vendor first.')
            return redirect('become_vendor')
        if request.user.vendor.status != 'approved':
            messages.warning(request, 'Your vendor account is pending approval.')
            return redirect('vendor_pending')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@vendor_required
def vendor_dashboard(request):
    vendor = request.user.vendor
    
    # Stats
    total_products = Product.objects.filter(vendor=vendor).count()
    total_orders = OrderItem.objects.filter(vendor=vendor).count()
    pending_orders = OrderItem.objects.filter(vendor=vendor, status='pending').count()
    
    # Recent orders
    recent_orders = OrderItem.objects.filter(vendor=vendor).select_related('order', 'product')[:5]
    
    context = {
        'vendor': vendor,
        'total_products': total_products,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'recent_orders': recent_orders,
    }
    return render(request, 'vendors/dashboard.html', context)


@login_required
@vendor_required
def vendor_products(request):
    vendor = request.user.vendor
    products = Product.objects.filter(vendor=vendor).order_by('-created_at')
    
    context = {
        'vendor': vendor,
        'products': products,
    }
    return render(request, 'vendors/products.html', context)


@login_required
@vendor_required
def vendor_orders(request):
    vendor = request.user.vendor
    order_items = OrderItem.objects.filter(vendor=vendor).select_related('order', 'product').order_by('-order__created_at')
    
    context = {
        'vendor': vendor,
        'order_items': order_items,
    }
    return render(request, 'vendors/orders.html', context)



@login_required
@vendor_required
def add_product(request):
    vendor = request.user.vendor
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = vendor
            product.save()
            messages.success(request, 'Product added successfully!')
            return redirect('vendor_products')
    else:
        form = ProductForm()
    
    context = {
        'vendor': vendor,
        'form': form,
    }
    return render(request, 'vendors/add_product.html', context)


@login_required
@vendor_required
def edit_product(request, product_id):
    vendor = request.user.vendor
    product = get_object_or_404(Product, id=product_id, vendor=vendor)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('vendor_products')
    else:
        form = ProductForm(instance=product)
    
    context = {
        'vendor': vendor,
        'form': form,
        'product': product,
    }
    return render(request, 'vendors/edit_product.html', context)


@login_required
@vendor_required
def delete_product(request, product_id):
    vendor = request.user.vendor
    product = get_object_or_404(Product, id=product_id, vendor=vendor)
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('vendor_products')
    
    return render(request, 'vendors/delete_product.html', {'product': product, 'vendor': vendor})

@login_required
@vendor_required
def update_order_status(request, item_id):
    vendor = request.user.vendor
    order_item = get_object_or_404(OrderItem, id=item_id, vendor=vendor)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['pending', 'processing', 'shipped', 'delivered', 'cancelled']:
            order_item.status = new_status
            order_item.save()
            messages.success(request, f'Order status updated to {new_status}')
    
    return redirect('vendor_orders')


@login_required
@vendor_required
def store_settings(request):
    vendor = request.user.vendor
    
    if request.method == 'POST':
        form = VendorRegistrationForm(request.POST, request.FILES, instance=vendor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Store settings updated successfully!')
            return redirect('store_settings')
    else:
        form = VendorRegistrationForm(instance=vendor)
    
    context = {
        'vendor': vendor,
        'form': form,
    }
    return render(request, 'vendors/store_settings.html', context)


@login_required
@vendor_required
def product_variants(request, product_id):
    vendor = request.user.vendor
    product = get_object_or_404(Product, id=product_id, vendor=vendor)
    variants = product.variants.all()
    
    context = {
        'vendor': vendor,
        'product': product,
        'variants': variants,
    }
    return render(request, 'vendors/product_variants.html', context)


@login_required
@vendor_required
def add_variant(request, product_id):
    vendor = request.user.vendor
    product = get_object_or_404(Product, id=product_id, vendor=vendor)
    
    if request.method == 'POST':
        form = ProductVariantForm(request.POST, request.FILES)
        if form.is_valid():
            variant = form.save(commit=False)
            variant.product = product
            variant.save()
            messages.success(request, 'Variant added successfully!')
            return redirect('product_variants', product_id=product.id)
    else:
        form = ProductVariantForm()
    
    context = {
        'vendor': vendor,
        'product': product,
        'form': form,
    }
    return render(request, 'vendors/add_variant.html', context)


@login_required
@vendor_required
def edit_variant(request, variant_id):
    vendor = request.user.vendor
    variant = get_object_or_404(ProductVariant, id=variant_id, product__vendor=vendor)
    
    if request.method == 'POST':
        form = ProductVariantForm(request.POST, request.FILES, instance=variant)
        if form.is_valid():
            form.save()
            messages.success(request, 'Variant updated successfully!')
            return redirect('product_variants', product_id=variant.product.id)
    else:
        form = ProductVariantForm(instance=variant)
    
    context = {
        'vendor': vendor,
        'product': variant.product,
        'variant': variant,
        'form': form,
    }
    return render(request, 'vendors/edit_variant.html', context)


@login_required
@vendor_required
def delete_variant(request, variant_id):
    vendor = request.user.vendor
    variant = get_object_or_404(ProductVariant, id=variant_id, product__vendor=vendor)
    product_id = variant.product.id
    
    if request.method == 'POST':
        variant.delete()
        messages.success(request, 'Variant deleted successfully!')
        return redirect('product_variants', product_id=product_id)
    
    return redirect('product_variants', product_id=product_id)


def vendor_store(request, slug):
    """Public vendor store page"""
    vendor = get_object_or_404(Vendor, slug=slug, status='approved', is_active=True)
    products = Product.objects.filter(
        vendor=vendor, 
        status='published', 
        is_active=True
    ).select_related('category')
    
    context = {
        'vendor': vendor,
        'products': products,
    }
    return render(request, 'vendors/store.html', context)