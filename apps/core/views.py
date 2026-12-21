from django.shortcuts import render
from apps.products.models import Product, Category

def home(request):
    featured_products = Product.objects.filter(
        status='published', 
        is_active=True, 
        is_featured=True
    ).select_related('vendor')[:8]
    
    latest_products = Product.objects.filter(
        status='published', 
        is_active=True
    ).select_related('vendor').order_by('-created_at')[:8]
    
    categories = Category.objects.filter(is_active=True)[:6]
    
    context = {
        'featured_products': featured_products,
        'latest_products': latest_products,
        'categories': categories,
    }
    return render(request, 'home.html', context)
