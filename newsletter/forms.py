from django import forms

from .models import NewsletterSubscriber


class NewsletterForm(forms.ModelForm):
    """Allow visitors to subscribe to the shop newsletter."""

    class Meta:
        model = NewsletterSubscriber
        fields = ['email']

        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your email address',
                'aria-label': 'Your email address',
            }),
        }

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if NewsletterSubscriber.objects.filter(
            email__iexact=email
        ).exists():
            raise forms.ValidationError(
                'This email address is already registered.'
            )

        return email
