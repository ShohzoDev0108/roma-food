from django.contrib import admin
from .models import Category, Product, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_ru', 'order']
    list_editable = ['order']
    search_fields = ['name', 'name_ru']
    fields = ['name', 'name_ru', 'order', 'icon']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_ru', 'category', 'price', 'old_price', 'is_available']
    list_filter = ['category', 'is_available']
    list_editable = ['price', 'old_price', 'is_available']
    search_fields = ['name', 'name_ru']
    fields = [
        'category', 'name', 'name_ru', 'description', 'description_ru',
        'price', 'old_price', 'image', 'is_available',
    ]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['price_at_order']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'table_number', 'status', 'created_at', 'total_price']
    list_filter = ['status']
    list_editable = ['status']
    inlines = [OrderItemInline]
