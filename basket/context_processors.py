def basket_contents(request):
    """Make the basket item count available to all templates."""

    basket = request.session.get('basket', {})
    basket_count = sum(basket.values())

    return {
        'basket_count': basket_count,
    }
