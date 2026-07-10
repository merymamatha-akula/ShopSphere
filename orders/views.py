from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Order, OrderItem
from products.models import Product


@login_required
def checkout(request):

    profile = getattr(request.user, "userprofile", None)

    if profile is None:
        return redirect("profile")

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cart_detail")

    if (
        not profile.phone
        or not profile.address
        or not profile.city
        or not profile.pincode
    ):
        return redirect("profile")

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal,
        })

    if request.method == "POST":
        return redirect("payment")

    return render(
        request,
        "orders/checkout.html",
        {
            "cart_items": cart_items,
            "total": total,
            "profile": profile,
        },
    )


@login_required
def payment(request):

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cart_detail")

    profile = request.user.userprofile

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal,
        })

    if request.method == "POST":

        order = Order.objects.create(
            user=request.user,
            full_name=request.user.get_full_name() or request.user.username,
            email=request.user.email,
            phone=profile.phone,
            address=profile.address,
            city=profile.city,
            pincode=profile.pincode,
        )

        for item in cart_items:

            product = item["product"]
            quantity = item["quantity"]

            if product.stock < quantity:
                return redirect("cart_detail")

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price,
            )

            product.stock -= quantity
            product.save()

        request.session["cart"] = {}

        return render(
            request,
            "orders/success.html",
            {
                "order": order,
            },
        )

    return render(
        request,
        "orders/payment.html",
        {
            "cart_items": cart_items,
            "total": total,
        },
    )


@login_required
def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by("-id")

    return render(
        request,
        "orders/my_orders.html",
        {
            "orders": orders
        },
    )