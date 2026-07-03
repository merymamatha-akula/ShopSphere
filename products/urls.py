from django.urls import path
from .views import (
    product_list,
    product_detail,
    add_to_wishlist,
    wishlist,
    remove_from_wishlist
)

urlpatterns = [
    path('', product_list, name='product_list'),

    path(
        'product/<int:id>/',
        product_detail,
        name='product_detail'
    ),

    path(
        'wishlist/add/<int:product_id>/',
        add_to_wishlist,
        name='add_to_wishlist'
    ),
    path(
        'wishlist/',
        wishlist,
        name='wishlist'
        ),
    path(
        'wishlist/remove/<int:product_id>/',
        remove_from_wishlist,
        name='remove_from_wishlist'
        ),
]