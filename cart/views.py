from django.shortcuts import render, redirect
from products.models import Product
from django.contrib import messages


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    product = Product.objects.get(id=product_id)

    current_quantity = cart.get(product_id, 0)

    if current_quantity < product.stock:

        if product_id in cart:
            cart[product_id] += 1
        else:
            cart[product_id] = 1

    else:

        messages.warning(
            request,
            f"Only {product.stock} items available in stock."
        )

    request.session['cart'] = cart

    return redirect('cart_detail')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart

    return redirect('cart_detail')

def increase_quantity(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    product = Product.objects.get(id=product_id)

    if product_id in cart:

        if cart[product_id] < product.stock:

            cart[product_id] += 1

        else:

            messages.warning(
            request,
            f"Only {product.stock} items available in stock."
    )
    request.session['cart'] = cart

    return redirect('cart_detail')


def decrease_quantity(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:

        if cart[product_id] > 1:
            cart[product_id] -= 1
        else:
            del cart[product_id]

    request.session['cart'] = cart

    return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})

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
        'cart/cart_detail.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )