from django import forms
from django.contrib.auth.models import User

from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            'phone',
            'skills',
            'resume',
            'company_name',
            'company_description',
            'company_website',
        ]

        widgets = {
            'skills': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Python, Django, MySQL, HTML, CSS...'
                }
            ),

            'company_description': forms.Textarea(
                attrs={
                    'rows': 5,
                    'placeholder': 'Tell candidates about your company...'
                }
            ),
        }

    def __init__(self, *args, **kwargs):

        role = kwargs.pop('role', None)

        super().__init__(*args, **kwargs)

        if role == 'job_seeker':

            self.fields.pop('company_name')
            self.fields.pop('company_description')
            self.fields.pop('company_website')

        elif role == 'recruiter':

            self.fields.pop('skills')
            self.fields.pop('resume')
class RegisterForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput,
        label="Confirm Password"
    )

    ROLE_CHOICES = (
        ('job_seeker', 'Job Seeker'),
        ('recruiter', 'Recruiter'),
    )

    role = forms.ChoiceField(
        choices=ROLE_CHOICES
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')

        if password and password2 and password != password2:
            raise forms.ValidationError(
                "Passwords do not match."
            )

        return cleaned_data