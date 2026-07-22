from django.contrib import admin
from .models import Category, Product, ProductVariant, Order, OrderItem, RestaurantSettings


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_ru', 'order']
    list_editable = ['order']
    search_fields = ['name', 'name_ru']
    fields = ['name', 'name_ru', 'order', 'icon']


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1
    fields = ['label', 'label_ru', 'price', 'order']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_ru', 'category', 'price', 'old_price', 'is_available', 'order']
    list_filter = ['category', 'is_available']
    list_editable = ['price', 'old_price', 'is_available', 'order']
    search_fields = ['name', 'name_ru']
    fields = [
        'category', 'name', 'name_ru', 'description', 'description_ru',
        'price', 'old_price', 'image', 'is_available', 'order',
    ]
    inlines = [ProductVariantInline]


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


@admin.register(RestaurantSettings)
class RestaurantSettingsAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Biz haqimizda", {
            'fields': ['about_us', 'about_us_ru', 'working_hours', 'working_hours_ru'],
        }),
        ("Aloqa ma'lumotlari", {
            'fields': ['address', 'address_ru', 'google_maps_url', 'phone'],
        }),
        ("Ijtimoiy tarmoqlar va yetkazib berish", {
            'fields': ['instagram_url', 'telegram_url', 'yandex_eats_url'],
        }),
    ]

    def has_add_permission(self, request):
        if RestaurantSettings.objects.exists():
            return False
        return super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False
