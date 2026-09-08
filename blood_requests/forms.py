from django import forms

from .models import BloodRequest


class BloodRequestForm(forms.ModelForm):

    class Meta:

        model = BloodRequest

        fields = [
            'blood_group',
            'units_required',
            'hospital_name',
            'city',
            'address',
            'urgency',
            'reason',
        ]

        widgets = {

            'blood_group': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'units_required': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'min': '1',
                    'placeholder': 'Enter number of units'
                }
            ),

            'hospital_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter hospital name'
                }
            ),

            'city': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter city'
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Enter hospital address'
                }
            ),

            'urgency': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'reason': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Explain why blood is required'
                }
            ),
        }

    def clean_units_required(self):

        units = self.cleaned_data['units_required']

        if units < 1:
            raise forms.ValidationError(
                'At least 1 unit of blood is required.'
            )

        if units > 20:
            raise forms.ValidationError(
                'Please contact the blood bank directly for large requests.'
            )

        return units