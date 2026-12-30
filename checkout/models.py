import uuid

from django.conf import settings
from django.db import models

from products.models import Product


class Order(models.Model):
    """Store customer orders and delivery information."""

    STATUS_CHOICES = [
        ('pending', 'Pending payment'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ]

    order_number = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='orders'
    )

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    address_line_1 = models.CharField(max_length=150)
    address_line_2 = models.CharField(
        max_length=150,
        blank=True
    )
    town_or_city = models.CharField(max_length=100)
    postcode = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    stripe_session_id = models.CharField(
        max_length=255,
        blank=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return str(self.order_number)


class OrderItem(models.Model):
    """Store individual products purchased within an order."""

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    product_name = models.CharField(max_length=150)

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    @property
    def subtotal(self):
        """Calculate the total price for this order item."""
        return self.price * self.quantity

    def __str__(self):
        return f'{self.quantity} x {self.product_name}'
