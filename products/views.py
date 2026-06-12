from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def product_list(request):
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search')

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

    return render(
        request,
        'products/product_list.html',
        {
            'products': products,
            'categories': categories
        }
    )


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    return render(
        request,
        'products/product_detail.html',
        {'product': product}
    )