from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    """Display purchased products within an order."""

    model = OrderItem
    extra = 0

    readonly_fields = (
        'product',
        'product_name',
        'quantity',
        'price',
        'subtotal',
    )

    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Allow administrators to view customer orders."""

    list_display = (
        'order_number',
        'full_name',
        'email',
        'created_at',
        'total',
        'status',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'order_number',
        'full_name',
        'email',
    )

    readonly_fields = (
        'order_number',
        'created_at',
        'total',
        'status',
        'stripe_session_id',
    )

    inlines = [OrderItemInline]

    def has_add_permission(self, request):
        return False
