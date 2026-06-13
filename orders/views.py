from django.shortcuts import render, redirect
from .models import Order


def checkout(request):

    if request.method == 'POST':

        Order.objects.create(
            full_name=request.POST['full_name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            city=request.POST['city'],
            pincode=request.POST['pincode']
        )

        return render(
            request,
            'orders/success.html'
        )

    return render(
        request,
        'orders/checkout.html'
    )