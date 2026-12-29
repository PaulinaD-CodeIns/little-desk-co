from decimal import Decimal

import stripe

from django.conf import settings
from django.contrib import messages
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from products.models import Product

from .forms import OrderForm
from .models import Order, OrderItem


stripe.api_key = settings.STRIPE_SECRET_KEY


@require_http_methods(['GET', 'POST'])
def checkout(request):
    """Collect delivery details and create a Stripe payment session."""

    basket = request.session.get('basket', {})

    if not basket:
        messages.error(request, 'Your basket is empty.')
        return redirect('product_list')

    products = Product.objects.filter(
        pk__in=basket.keys(),
        is_available=True
    )

    basket_items = []
    total = Decimal('0.00')

    for product in products:
        quantity = basket[str(product.id)]
        subtotal = product.price * quantity

        total += subtotal

        basket_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    if len(basket_items) != len(basket):
        request.session['basket'] = {
            str(item['product'].id): item['quantity']
            for item in basket_items
        }

        messages.warning(
            request,
            'Unavailable products have been removed from your basket.'
        )

        return redirect('view_basket')

    if not basket_items or total <= 0:
        messages.error(request, 'Your basket cannot be processed.')
        return redirect('view_basket')

    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():

            with transaction.atomic():
                order = form.save(commit=False)
                order.total = total

                if request.user.is_authenticated:
                    order.user = request.user

                order.save()

                line_items = []

                for item in basket_items:
                    product = item['product']

                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        product_name=product.name,
                        quantity=item['quantity'],
                        price=product.price,
                    )

                    line_items.append({
                        'price_data': {
                            'currency': settings.STRIPE_CURRENCY,
                            'product_data': {
                                'name': product.name,
                            },
                            'unit_amount': int(product.price * 100),
                        },
                        'quantity': item['quantity'],
                    })

            success_url = (
                settings.SITE_URL + reverse('checkout_success')
            )

            success_url += '?session_id={CHECKOUT_SESSION_ID}'

            cancel_url = (
                settings.SITE_URL + reverse('checkout_cancel')
            )

            try:
                session = stripe.checkout.Session.create(
                    allowed_payment_method_types=['card'],
                    line_items=line_items,
                    mode='payment',
                    customer_email=order.email,
                    success_url=success_url,
                    cancel_url=cancel_url,
                    client_reference_id=str(order.order_number),
                    metadata={
                        'order_number': str(order.order_number),
                    },
                    idempotency_key=str(order.order_number),
                )

            except stripe.StripeError:
            

                messages.error(
                    request,
                    'Unable to start payment. Please try again.'
                )

                return redirect('checkout')

            order.stripe_session_id = session.id
            order.save(update_fields=['stripe_session_id'])

            checkout_orders = request.session.get(
                'checkout_orders', []
            )

            checkout_orders.append(str(order.order_number))
            request.session['checkout_orders'] = checkout_orders

            return redirect(session.url)

    else:
        initial = {}

        if request.user.is_authenticated:
            initial['email'] = request.user.email
            initial['full_name'] = request.user.get_full_name()

        form = OrderForm(initial=initial)

    context = {
        'form': form,
        'basket_items': basket_items,
        'total': total,
    }

    return render(request, 'checkout/checkout.html', context)


def checkout_success(request):
    """Verify a Stripe payment and display the confirmed order."""

    session_id = request.GET.get('session_id')

    if not session_id:
        messages.error(request, 'Payment reference not found.')
        return redirect('view_basket')

    order = get_object_or_404(
        Order,
        stripe_session_id=session_id
    )

    checkout_orders = request.session.get('checkout_orders', [])

    if str(order.order_number) not in checkout_orders:
        messages.error(request, 'Unable to access this order.')
        return redirect('home')

    try:
        session = stripe.checkout.Session.retrieve(session_id)

    except stripe.StripeError:
        messages.error(request, 'Unable to verify your payment.')
        return redirect('view_basket')

    if (
        session.payment_status != 'paid'
        or session.amount_total != int(order.total * 100)
        or session.currency != settings.STRIPE_CURRENCY
        or session.client_reference_id != str(order.order_number)
    ):
        messages.warning(request, 'Your payment has not been confirmed.')
        return redirect('view_basket')

    order.status = 'paid'
    order.save(update_fields=['status'])

    completed_orders = request.session.get('completed_orders', [])

    if str(order.order_number) not in completed_orders:
        basket = request.session.get('basket', {})

        for item in order.items.all():
            product_key = str(item.product_id)

            if product_key in basket:
                remaining = basket[product_key] - item.quantity

                if remaining > 0:
                    basket[product_key] = remaining
                else:
                    del basket[product_key]

        request.session['basket'] = basket

        completed_orders.append(str(order.order_number))
        request.session['completed_orders'] = completed_orders

    return render(
        request,
        'checkout/checkout_success.html',
        {'order': order}
    )


def checkout_cancel(request):
    """Return customers to their basket after cancelling payment."""

    messages.info(
        request,
        'Payment cancelled. Your basket has been saved.'
    )

    return redirect('view_basket')