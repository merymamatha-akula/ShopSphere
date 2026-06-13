from django.urls import path
from .views import (
    cart_detail,
    add_to_cart,
    remove_from_cart,
    increase_quantity,
    decrease_quantity
)

urlpatterns = [
    path('', cart_detail, name='cart_detail'),

    path(
        'add/<int:product_id>/',
        add_to_cart,
        name='add_to_cart'
    ),

    path(
        'remove/<int:product_id>/',
        remove_from_cart,
        name='remove_from_cart'
    ),

    path(
        'increase/<int:product_id>/',
        increase_quantity,
        name='increase_quantity'
    ),

    path(
        'decrease/<int:product_id>/',
        decrease_quantity,
        name='decrease_quantity'
    ),
]