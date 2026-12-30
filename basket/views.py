from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST

from products.models import Product


def view_basket(request):
    """Display basket items and calculate the total cost."""

    basket = request.session.get('basket', {})
    basket_items = []
    total = Decimal('0.00')

    products = Product.objects.filter(
        pk__in=basket.keys(),
        is_available=True
    )

    for product in products:
        quantity = basket[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal

        basket_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    context = {
        'basket_items': basket_items,
        'total': total,
    }

    return render(request, 'basket/basket.html', context)


@require_POST
def add_to_basket(request, product_id):
    """Add a product to the customer's basket."""

    product = get_object_or_404(
        Product,
        pk=product_id,
        is_available=True
    )

    try:
        quantity = int(request.POST.get('quantity', 1))

        if quantity < 1 or quantity > 99:
            raise ValueError

    except (ValueError, TypeError):
        messages.error(request, 'Please enter a valid quantity.')
        return redirect('product_detail', product_id=product.id)

    basket = request.session.get('basket', {})
    product_key = str(product.id)

    new_quantity = basket.get(product_key, 0) + quantity

    if new_quantity > 99:
        messages.error(request, 'Maximum quantity is 99 per product.')
        return redirect('product_detail', product_id=product.id)

    basket[product_key] = new_quantity
    request.session['basket'] = basket

    messages.success(
        request,
        f'{product.name} added to your basket.'
    )

    return redirect('product_detail', product_id=product.id)


@require_POST
def update_basket(request, product_id):
    """Update the quantity of a product in the basket."""

    product = get_object_or_404(
        Product,
        pk=product_id,
        is_available=True
    )

    basket = request.session.get('basket', {})
    product_key = str(product.id)

    if product_key not in basket:
        messages.error(request, 'This product is not in your basket.')
        return redirect('view_basket')

    try:
        quantity = int(request.POST.get('quantity', 1))

        if quantity < 1 or quantity > 99:
            raise ValueError

    except (ValueError, TypeError):
        messages.error(request, 'Please enter a valid quantity.')
        return redirect('view_basket')

    basket[product_key] = quantity
    request.session['basket'] = basket

    messages.success(request, 'Your basket has been updated.')

    return redirect('view_basket')


@require_POST
def remove_from_basket(request, product_id):
    """Remove a product from the customer's basket."""

    basket = request.session.get('basket', {})
    product_key = str(product_id)

    if product_key in basket:
        del basket[product_key]
        request.session['basket'] = basket

        messages.success(request, 'Product removed from your basket.')

    return redirect('view_basket')
