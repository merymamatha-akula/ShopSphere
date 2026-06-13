from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order


@login_required
def checkout(request):

    if request.method == 'POST':

        Order.objects.create(
            user=request.user,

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