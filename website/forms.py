from django import forms
from .models import Consultation


class ConsultationForm(forms.ModelForm):

    class Meta:
        model = Consultation

        fields = [
            'name',
            'phone',
            'project_type',
            'location',
        ]

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                'Please enter a valid name.'
            )

        return name


class ContactForm(ConsultationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                'placeholder': 'Enter Email Address'
            }
        )
    )

    message = forms.CharField(
        required=True,
        max_length=2000,
        widget=forms.Textarea(
            attrs={'rows': 3}
        )
    )

    class Meta:
        model = Consultation

        fields = [
            'name',
            'email',
            'phone',
            'project_type',
            'location',
            'message',
        ]

        widgets = {
            'name': forms.TextInput(
                attrs={'placeholder': 'Name'}
            ),
            'phone': forms.TextInput(
                attrs={
                    'placeholder': 'Phone Number',
                    'maxlength': '10',
                    'inputmode': 'numeric',
                    'type': 'tel',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['project_type'].choices = [
            ('', 'Select type'),
            *Consultation.PROJECT_TYPES
        ]

    def clean_message(self):
        message = self.cleaned_data['message'].strip()

        if len(message) < 5:
            raise forms.ValidationError(
                'Please enter a valid message.'
            )

        return message