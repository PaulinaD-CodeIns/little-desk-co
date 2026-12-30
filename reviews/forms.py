from django import forms

from .models import ProductReview


class ProductReviewForm(forms.ModelForm):
    """Allow customers to submit and edit product reviews."""

    rating = forms.TypedChoiceField(
        choices=[
            (5, '5 stars - Excellent'),
            (4, '4 stars - Very good'),
            (3, '3 stars - Good'),
            (2, '2 stars - Fair'),
            (1, '1 star - Poor'),
        ],
        coerce=int,
        widget=forms.Select(attrs={
            'class': 'form-select',
        })
    )

    class Meta:
        model = ProductReview
        fields = ['rating', 'comment']

        labels = {
            'rating': 'Your rating',
            'comment': 'Your review',
        }

        widgets = {
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell us what you think of this product...',
                'maxlength': 1000,
            }),
        }