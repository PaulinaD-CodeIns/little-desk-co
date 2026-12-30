from django.conf import settings
from django.db import models

from products.models import Product


class DeskBoard(models.Model):
    """A personalised stationery collection created by a customer."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='deskboards'
    )
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    products = models.ManyToManyField(
        Product,
        blank=True,
        related_name='deskboards'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return self.title
