from django.db import models


class Category(models.Model):
    """Represents a category of stationery products."""

    class Meta:
        verbose_name_plural = 'Categories'

    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    """Represents a product available for purchase."""

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products'
    )
    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.CharField(max_length=255, blank=True)
    image_alt = models.CharField(
        max_length=255,
        blank=True,
        help_text=(
            'Describe the appearance of the product image '
            'for customers using screen readers.'
        )
    )
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
