from django.shortcuts import render
from .models import Category


def home(request):
    """Display the homepage and available product categories."""
    categories = Category.objects.all().order_by('name')

    context = {
        'categories': categories,
    }

    return render(request, 'home.html', context)