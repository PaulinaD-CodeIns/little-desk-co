from django.contrib import messages
from django.db import IntegrityError, transaction
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from .forms import NewsletterForm


@require_POST
def subscribe_newsletter(request):
    """Process newsletter subscriptions from website visitors."""

    form = NewsletterForm(request.POST)

    if form.is_valid():
        try:
            with transaction.atomic():
                form.save()

        except IntegrityError:
            messages.warning(
                request,
                'This email address is already registered.'
            )

        else:
            messages.success(
                request,
                'Thank you for joining our little community!'
            )

    else:
        for error in form.errors.get('email', []):
            messages.error(request, error)

    return redirect('home')
