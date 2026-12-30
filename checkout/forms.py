from django import forms

from .models import Order


class OrderForm(forms.ModelForm):
    """Collect customer contact and delivery information."""

    class Meta:
        model = Order

        fields = (
            'full_name',
            'email',
            'address_line_1',
            'address_line_2',
            'town_or_city',
            'postcode',
        )

        labels = {
            'full_name': 'Full name',
            'email': 'Email address',
            'address_line_1': 'Address line 1',
            'address_line_2': 'Address line 2 (optional)',
            'town_or_city': 'Town or city',
            'postcode': 'Postcode',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
