from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.contrib.sitemaps.views import sitemap
from products.views import home, contact
from products.sitemaps import StaticViewSitemap, ProductSitemap


sitemaps = {
    'static': StaticViewSitemap,
    'products': ProductSitemap,
}


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('products/', include('products.urls')),
    path('accounts/', include('accounts.urls')),
    path('basket/', include('basket.urls')),
    path('checkout/', include('checkout.urls')),
    path('boards/', include('boards.urls')),
    path('reviews/', include('reviews.urls')),
    path('newsletter/', include('newsletter.urls')),
    path('contact/', contact, name='contact'),
    path(
        'robots.txt',
        TemplateView.as_view(
            template_name='robots.txt',
            content_type='text/plain',
            extra_context={
                'sitemap_url': f'{settings.SITE_URL}/sitemap.xml'
            },
        ),
        name='robots_txt',
    ),
    path(
        'sitemap.xml',
        sitemap,
        {'sitemaps': sitemaps},
        name='sitemap',
    ),
]
