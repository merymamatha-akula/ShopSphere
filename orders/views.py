from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem


@login_required
def checkout(request):

    if request.method == 'POST':

        order = Order.objects.create(
            user=request.user,

            full_name=request.POST['full_name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            city=request.POST['city'],
            pincode=request.POST['pincode']
        )

        cart = request.session.get('cart', {})

        from products.models import Product

        for product_id, quantity in cart.items():

            product = Product.objects.get(
                id=product_id
            )

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

        request.session['cart'] = {}

        return render(
            request,
            'orders/success.html'
        )

    return render(
        request,
        'orders/checkout.html'
    )
@login_required
def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-id')

    return render(
        request,
        'orders/my_orders.html',
        {
            'orders': orders
        }
    )