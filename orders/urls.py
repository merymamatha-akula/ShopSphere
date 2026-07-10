from django.urls import path
from .views import checkout, payment, my_orders

urlpatterns = [
    path(
        "",
        checkout,
        name="checkout",
    ),

    path(
        "payment/",
        payment,
        name="payment",
    ),

    path(
        "my-orders/",
        my_orders,
        name="my_orders",
    ),
]