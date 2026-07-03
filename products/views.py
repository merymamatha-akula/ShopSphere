from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Review, Wishlist
from django.contrib.auth.decorators import login_required
from django.db.models import Q


def product_list(request):

    category_slug = request.GET.get("category")
    search_query = request.GET.get("search")
    max_price = request.GET.get("max_price")
    sort_by = request.GET.get("sort")
    min_rating = request.GET.get("rating")

    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    if category_slug:
        products = products.filter(
            category__slug=category_slug
        )

    if search_query:
        products = products.filter(
            name__icontains=search_query
        )

    # Price Filter
    if max_price:
        products = products.filter(
            price__lte=max_price
        )
        
        # Sort Products

    if sort_by == "price_low":

        products = products.order_by("price")

    elif sort_by == "price_high":

        products = products.order_by("-price")

    elif sort_by == "newest":

        products = products.order_by("-created_at")
    # Rating Filter

    if min_rating:

        products = [
            product
            for product in products
            if product.get_average_rating() >= float(min_rating)
        ]

    wishlist_products = []

    if request.user.is_authenticated:
        wishlist_products = Wishlist.objects.filter(
            user=request.user
        ).values_list(
            "product_id",
            flat=True
        )

    return render(
        request,
        "products/product_list.html",
        {
            "products": products,
            "categories": categories,
            "wishlist_products": wishlist_products,
            "selected_price": max_price,
            "selected_sort": sort_by,
        }
    )


def product_detail(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    if request.method == 'POST':

        rating = request.POST['rating']
        comment = request.POST['comment']
        image = request.FILES.get('image')

        review_exists = Review.objects.filter(
            product=product,
            user=request.user
        ).exists()

        if not review_exists:

            Review.objects.create(
                product=product,
                user=request.user,
                rating=rating,
                comment=comment,
                image=image
            )

        return redirect(
            'product_detail',
            id=product.id
        )

    reviews = product.reviews.all().order_by(
        '-created_at'
    )

    user_reviewed = False
    in_wishlist = False

    if request.user.is_authenticated:
        user_reviewed = Review.objects.filter(
            product=product,
            user=request.user
        ).exists()

        in_wishlist = Wishlist.objects.filter(
            user=request.user,
            product=product
        ).exists()

    return render(
        request,
        'products/product_detail.html',
        {
            'product': product,
            'reviews': reviews,
            'user_reviewed': user_reviewed,
            'in_wishlist': in_wishlist
        }
    )

@login_required
def add_to_wishlist(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    next_page = request.GET.get("next")

    if next_page == "product":

        return redirect(
            "product_detail",
            id=product.id
        )

    return redirect("product_list")

@login_required
def wishlist(request):

    wishlist_items = Wishlist.objects.filter(
        user=request.user
    )

    return render(
        request,
        'products/wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )
@login_required
def remove_from_wishlist(request, product_id):

    Wishlist.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    next_page = request.GET.get("next")

    if next_page == "product":
        return redirect(
            "product_detail",
            id=product_id
        )

    elif next_page == "home":
        return redirect("product_list")

    return redirect("wishlist")