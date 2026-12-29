import re
from django import forms
from django.utils.translation import gettext_lazy as _
from .models import ContactRequest


class ContactRequestForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)
    consent = forms.BooleanField(required=True, label=_('I agree to the Privacy Policy'), widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}))

    class Meta:
        model = ContactRequest
        fields = ['phone', 'email']
        labels = {
            'phone': _('Phone'),
            'email': _('Email'),
        }
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': _('Phone'), 'autocomplete': 'tel', 'type': 'tel', 'inputmode': 'tel', 'dir': 'ltr'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': _('Email'), 'autocomplete': 'email', 'dir': 'ltr'}),
        }

    def clean_website(self):
        website = self.cleaned_data.get('website')
        if website:
            raise forms.ValidationError(_('Invalid submission.'))
        return website

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()

        if phone:
            normalized_phone = re.sub(r'[\s().-]', '', phone)

            if not re.fullmatch(r'\+?[0-9]{7,15}', normalized_phone):
                raise forms.ValidationError(_('Please enter a valid phone number.'))

        return phone

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        phone = cleaned_data.get('phone')

        if not email and not phone and 'email' not in self.errors and 'phone' not in self.errors:
            raise forms.ValidationError(_('Please provide your email or phone number.'))

        return cleaned_data