from django.shortcuts import redirect, render
from django.shortcuts import render, get_object_or_404

from django.contrib.auth.decorators import login_required
from apps.vendors.views import vendor_required
from .models import Product, Category
from apps.products.forms import ProductForm
from apps.products.models import Product
from apps.products.forms import ProductVariantForm
from apps.products.models import ProductVariant
from .models import Wishlist
from django.http import JsonResponse
from django.contrib import messages
from .forms import ReviewForm
from .models import Review
from django.db.models import Avg

def product_list(request):
    products = Product.objects.filter(status='published', is_active=True).select_related('vendor', 'category')
    categories = Category.objects.filter(is_active=True)
    
    # Filter by category (optional)
    category_slug = request.GET.get('category')
    if category_slug:
        products = products.filter(category__slug=category_slug)
        
    # Wishlist product IDs
    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = list(Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True))    
    
    context = {
        'products': products,
        'categories': categories,
        'wishlist_ids': wishlist_ids,
    }
    return render(request, 'products/product_list.html', context)



def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('vendor', 'category').prefetch_related('images', 'variants'),
        slug=slug,
        status='published',
        is_active=True
    )
    
    related_products = Product.objects.filter(
        category=product.category,
        status='published',
        is_active=True
    ).exclude(id=product.id)[:4]
    
    # Check if in wishlist
    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(user=request.user, product=product).exists()
    
    context = {
        'product': product,
        'related_products': related_products,
        'in_wishlist': in_wishlist,
    }
    return render(request, 'products/product_detail.html', context)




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



from django.db.models import Q

def search(request):
    query = request.GET.get('q', '')
    products = Product.objects.none()
    
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(short_description__icontains=query) |
            Q(vendor__store_name__icontains=query) |
            Q(category__name__icontains=query),
            status='published',
            is_active=True
        ).select_related('vendor', 'category').distinct()
    
    context = {
        'products': products,
        'query': query,
        'results_count': products.count() if query else 0,
    }
    return render(request, 'products/search.html', context)



@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id, status='published', is_active=True)
    
    wishlist_item = Wishlist.objects.filter(user=request.user, product=product).first()
    
    if wishlist_item:
        wishlist_item.delete()
        added = False
        message = 'Removed from wishlist'
    else:
        Wishlist.objects.create(user=request.user, product=product)
        added = True
        message = 'Added to wishlist'
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'added': added, 'message': message})
    
    messages.success(request, message)
    return redirect(request.META.get('HTTP_REFERER', 'product_list'))


@login_required
def wishlist_view(request):
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('product', 'product__vendor')
    context = {
        'wishlist_items': wishlist_items,
    }
    return render(request, 'products/wishlist.html', context)



@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id, status='published', is_active=True)
    
    # Check if already reviewed
    if Review.objects.filter(product=product, user=request.user).exists():
        messages.warning(request, 'You have already reviewed this product.')
        return redirect('product_detail', slug=product.slug)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, 'Review submitted successfully!')
            return redirect('product_detail', slug=product.slug)
    else:
        form = ReviewForm()
    
    return render(request, 'products/add_review.html', {'form': form, 'product': product})


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('vendor', 'category').prefetch_related('images', 'variants', 'reviews'),
        slug=slug,
        status='published',
        is_active=True
    )
    
    related_products = Product.objects.filter(
        category=product.category,
        status='published',
        is_active=True
    ).exclude(id=product.id)[:4]
    
    # Reviews
    reviews = product.reviews.filter(is_approved=True)
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    review_count = reviews.count()
    
    # Check if user already reviewed
    user_reviewed = False
    if request.user.is_authenticated:
        user_reviewed = Review.objects.filter(product=product, user=request.user).exists()
    
    # Wishlist check
    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(user=request.user, product=product).exists()
    
    context = {
        'product': product,
        'related_products': related_products,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
        'review_count': review_count,
        'user_reviewed': user_reviewed,
        'in_wishlist': in_wishlist,
    }
    return render(request, 'products/product_detail.html', context)

