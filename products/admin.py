from django.contrib import admin
from .models import Category, Product, Review, Wishlist


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    search_fields = ["name"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = [
        "name",
        "category",
        "price",
        "stock",
        "available",
        "updated_at",
    ]

    list_filter = [
        "category",
        "available",
    ]

    search_fields = [
        "name",
        "description",
    ]

    list_editable = [
        "price",
        "stock",
        "available",
    ]

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = ["category", "name"]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = [
        "product",
        "user",
        "rating",
        "created_at",
    ]

    list_filter = [
        "rating",
        "created_at",
    ]

    search_fields = [
        "product__name",
        "user__username",
    ]


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):

    list_display = [
        "user",
        "product",
        "created_at",
    ]

    search_fields = [
        "user__username",
        "product__name",
    ]