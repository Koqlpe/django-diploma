from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    fields = ('book', 'quantity', 'price')


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'items_count', 'updated_at')
    search_fields = ('user__username',)
    list_filter = ('updated_at',)
    inlines = [CartItemInline]
    
    def items_count(self, obj):
        return obj.items.count()
    items_count.short_description = "Товаров"


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'book', 'quantity', 'price', 'added_at')
    search_fields = ('cart__user__username', 'book__title')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ('book', 'quantity', 'price')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_amount', 'paid_date', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'customer__full_name')
    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'book', 'quantity', 'price')
    search_fields = ('order__user__username', 'book__title')
