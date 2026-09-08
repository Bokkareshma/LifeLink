from django import forms

from .models import DonorProfile


class DonorProfileForm(forms.ModelForm):

    class Meta:
        model = DonorProfile

        fields = [
            'blood_group',
            'date_of_birth',
            'gender',
            'address',
            'availability',
            'last_donation_date',
        ]

        widgets = {

            'blood_group': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'date_of_birth': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'gender': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Enter your complete address'
                }
            ),

            'availability': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),

            'last_donation_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
        }
class DonorSearchForm(forms.Form):

    blood_group = forms.ChoiceField(
        choices=[
            ('', 'All Blood Groups'),
            ('A+', 'A+'),
            ('A-', 'A-'),
            ('B+', 'B+'),
            ('B-', 'B-'),
            ('AB+', 'AB+'),
            ('AB-', 'AB-'),
            ('O+', 'O+'),
            ('O-', 'O-'),
        ],
        required=False,
        widget=forms.Select(
            attrs={
                'class': 'form-select'
            }
        )
    )

    city = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }
        )
    )

    available_only = forms.BooleanField(
        required=False,
        initial=True,
        widget=forms.CheckboxInput(
            attrs={
                'class': 'form-check-input'
            }
        )
    )