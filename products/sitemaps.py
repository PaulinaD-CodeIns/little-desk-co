from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Product


class BaseSitemap(Sitemap):
    protocol = 'https'
    changefreq = 'weekly'

    def get_domain(self, site=None):
        if settings.SITE_URL:
            return urlsplit(settings.SITE_URL).netloc

        return super().get_domain(site)


class StaticViewSitemap(BaseSitemap):

    def items(self):
        return ['home', 'product_list', 'contact']

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        priorities = {
            'home': 1.0,
            'product_list': 0.9,
            'contact': 0.5,
        }
        return priorities[item]


class ProductSitemap(BaseSitemap):
    priority = 0.8

    def items(self):
        return Product.objects.filter(
            is_available=True
        ).order_by('pk')

    def location(self, item):
        return reverse(
            'product_detail',
            args=[item.pk]
        )
