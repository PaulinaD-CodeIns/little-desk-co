from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods

from products.models import Product

from .forms import ProductReviewForm
from .models import ProductReview


@login_required
@require_http_methods(['GET', 'POST'])
def create_review(request, product_id):
    """Allow customers to review an available product."""

    product = get_object_or_404(
        Product,
        pk=product_id,
        is_available=True
    )

    if ProductReview.objects.filter(
        product=product,
        user=request.user
    ).exists():

        messages.warning(
            request,
            'You have already reviewed this product.'
        )

        return redirect(
            'product_detail',
            product_id=product.id
        )

    if request.method == 'POST':
        form = ProductReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user

            try:
                with transaction.atomic():
                    review.save()

            except IntegrityError:
                messages.warning(
                    request,
                    'Unable to save this review. '
                    'You may have already reviewed this product.'
                )

                return redirect(
                    'product_detail',
                    product_id=product.id
                )

            messages.success(
                request,
                'Thank you for sharing your review.'
            )

            return redirect(
                'product_detail',
                product_id=product.id
            )

    else:
        form = ProductReviewForm()

    return render(
        request,
        'reviews/review_form.html',
        {
            'form': form,
            'product': product,
            'page_title': 'Write a review',
        }
    )


@login_required
@require_http_methods(['GET', 'POST'])
def edit_review(request, review_id):
    """Allow customers to edit their own reviews."""

    review = get_object_or_404(
        ProductReview,
        pk=review_id,
        user=request.user,
        product__is_available=True
    )

    if request.method == 'POST':
        form = ProductReviewForm(
            request.POST,
            instance=review
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your review has been updated.'
            )

            return redirect(
                'product_detail',
                product_id=review.product.id
            )

    else:
        form = ProductReviewForm(instance=review)

    return render(
        request,
        'reviews/review_form.html',
        {
            'form': form,
            'product': review.product,
            'review': review,
            'page_title': 'Edit your review',
        }
    )


@login_required
@require_http_methods(['GET', 'POST'])
def delete_review(request, review_id):
    """Allow customers to delete their own reviews."""

    review = get_object_or_404(
        ProductReview,
        pk=review_id,
        user=request.user,
        product__is_available=True
    )

    product = review.product

    if request.method == 'POST':
        review.delete()

        messages.success(
            request,
            'Your review has been deleted.'
        )

        return redirect(
            'product_detail',
            product_id=product.id
        )

    return render(
        request,
        'reviews/review_confirm_delete.html',
        {
            'review': review,
            'product': product,
        }
    )
