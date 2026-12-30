from django import forms

from products.models import Product

from .models import DeskBoard


class DeskBoardForm(forms.ModelForm):
    """Allow customers to create and edit personal DeskBoards."""

    class Meta:
        model = DeskBoard
        fields = ['title', 'description', 'products']

        labels = {
            'title': 'Board name',
            'description': 'Description',
            'products': 'Choose your stationery',
        }

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. My Dream Desk',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your ideal workspace...',
            }),
            'products': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['products'].queryset = (
            Product.objects.filter(is_available=True)
            .order_by('name')
        )
