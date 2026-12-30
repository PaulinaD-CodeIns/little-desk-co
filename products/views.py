from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from django.db.models import Avg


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
    product = get_object_or_404(
        Product,
        pk=product_id,
        is_available=True
    )

    reviews = product.reviews.select_related('user').all()

    average_rating = reviews.aggregate(
        average=Avg('rating')
    )['average']

    user_review = None

    if request.user.is_authenticated:
        user_review = reviews.filter(
            user=request.user
        ).first()

    context = {
        'product': product,
        'reviews': reviews,
        'average_rating': average_rating,
        'review_count': reviews.count(),
        'user_review': user_review,
    }

    return render(
        request,
        'products/product_detail.html',
        context
    )


def contact(request):
    return render(request, 'contact.html')
