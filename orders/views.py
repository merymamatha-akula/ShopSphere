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

            # Prevent ordering more than available stock
            if product.stock < quantity:
                return redirect('cart_detail')

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

            # Reduce stock
            product.stock -= quantity
            product.save()

        # Empty cart after successful order
        request.session['cart'] = {}

        return render(
            request,
            'orders/success.html',
            {
                'order': order
            }
        )

    cart = request.session.get('cart', {})

    from products.models import Product

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(
        request,
        'orders/checkout.html',
        {
            'cart_items': cart_items,
            'total': total
        }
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