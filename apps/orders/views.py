from django.shortcuts import render, redirect
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.cart.views import get_or_create_cart
from .models import Order, OrderItem

@login_required
def checkout(request):
    cart = get_or_create_cart(request)
    
    if not cart.items.exists():
        messages.warning(request, 'Your cart is empty!')
        return redirect('cart')
    
    if request.method == 'POST':
        # Create Order
        order = Order.objects.create(
            user=request.user,
            subtotal=cart.subtotal,
            total=cart.total,
            shipping_name=request.POST.get('shipping_name'),
            shipping_phone=request.POST.get('shipping_phone'),
            shipping_address=request.POST.get('shipping_address'),
            shipping_city=request.POST.get('shipping_city'),
            shipping_state=request.POST.get('shipping_state'),
            shipping_pincode=request.POST.get('shipping_pincode'),
        )
        
        # Create Order Items
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                vendor=item.product.vendor,
                product=item.product,
                variant=item.variant,
                product_name=item.product.name,
                product_image=item.product.thumbnail,  # ← Yeh add karo
                variant_attributes=item.variant.attributes if item.variant else {},
                sku=item.variant.sku if item.variant else '',
                quantity=item.quantity,
                unit_price=item.unit_price,
    )
        
        # Clear cart
        cart.items.all().delete()
        
        messages.success(request, f'Order placed successfully! Order Number: {order.order_number}')
        return redirect('order_success', order_number=order.order_number)
    
    context = {
        'cart': cart,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def order_success(request, order_number):
    order = Order.objects.get(order_number=order_number, user=request.user)
    return render(request, 'orders/order_success.html', {'order': order})

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items')
    context = {
        'orders': orders,
    }
    return render(request, 'orders/my_orders.html', context)


@login_required
def order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    context = {
        'order': order,
    }
    return render(request, 'orders/order_detail.html', context)
