from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class PartnerRegistrationForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Your Name'})
    )
    phone = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={'placeholder': 'Phone Number', 'pattern': '[0-9]{10}'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'placeholder': 'E-Mail Id'})
    )
    city = forms.ChoiceField(
        choices=[
            ('', 'Select a City'),
            ('mumbai', 'Mumbai'),
            ('delhi', 'Delhi'),
            ('bangalore', 'Bangalore'),
            ('chennai', 'Chennai'),
            ('kolkata', 'Kolkata'),
            ('hyderabad', 'Hyderabad'),
            ('pune', 'Pune'),
            ('ahmedabad', 'Ahmedabad'),
            ('jaipur', 'Jaipur'),
            ('other', 'Other'),
        ]
    )
    pincode = forms.CharField(
        max_length=6,
        widget=forms.TextInput(attrs={'placeholder': 'Pin Code', 'pattern': '[0-9]{6}'})
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError('Enter a valid 10-digit phone number')
        return phone

    def clean_pincode(self):
        pincode = self.cleaned_data['pincode']
        if not pincode.isdigit() or len(pincode) != 6:
            raise forms.ValidationError('Enter a valid 6-digit pin code')
        return pincode
    
class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'E-mail Id'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})