from django import forms
from django.utils.translation import gettext_lazy as _
from .models import ContactRequest, Service


class ContactRequestForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)
    consent = forms.BooleanField(required=True, label=_('I agree to the Privacy Policy'))

    class Meta:
        model = ContactRequest
        fields = ['name', 'email', 'phone', 'service', 'budget', 'message']
        labels = {
            'name': _('Your name'),
            'email': _('Email'),
            'phone': _('Phone'),
            'service': _('Service'),
            'budget': _('Estimated budget (ILS)'),
            'message': _('Tell me about your project'),
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': _('Your name'), 'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@email.com', 'autocomplete': 'email'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+972', 'autocomplete': 'tel', 'type': 'tel'}),
            'service': forms.Select(attrs={'class': 'form-select'}),
            'budget': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '3500', 'min': '0', 'step': '0.01'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': _('Describe your project')}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['service'].queryset = Service.objects.filter(is_active=True)
        self.fields['service'].empty_label = _('Select a service')
        self.fields['budget'].min_value = 0
        self.fields['consent'].widget.attrs.update({'class': 'form-check-input'})

    def clean_website(self):
        website = self.cleaned_data.get('website')
        if website:
            raise forms.ValidationError(_('Invalid submission.'))
        return website

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        phone = cleaned_data.get('phone')

        if not email and not phone:
            raise forms.ValidationError(_('Please provide your email or phone number.'))

        return cleaned_data