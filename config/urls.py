from django.contrib import admin
from django.urls import path, include
from products.views import home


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
]