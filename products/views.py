from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def home(request):
    """Display the homepage and available product categories."""
    categories = Category.objects.all().order_by('name')

    context = {
        'categories': categories,
    }

    return render(request, 'home.html', context)


def product_list(request):
    """Display available products with optional category filtering."""
    products = Product.objects.filter(is_available=True).order_by('name')
    categories = Category.objects.all().order_by('name')

    selected_category = None
    category_id = request.GET.get('category')

    if category_id:
        selected_category = get_object_or_404(
            Category, pk=category_id
        )
        products = products.filter(category=selected_category)

    context = {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
    }

    return render(request, 'products/product_list.html', context)


def product_detail(request, product_id):
    """Display an individual available product."""
    product = get_object_or_404(
        Product, pk=product_id, is_available=True
    )

    context = {
        'product': product,
    }

    return render(request, 'products/product_detail.html', context)