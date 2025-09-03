from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms import DateInput
from .models import Category, Product, HomeService

class SignUpForm(UserCreationForm):
    email = forms.EmailField(max_length=254, required=True, help_text='Required. Enter a valid email address.')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class PaymentForm(forms.Form):
    card_number = forms.CharField(
        max_length=16, 
        widget=forms.TextInput(attrs={'placeholder': 'Card Number'})
    )
    expiry_date = forms.CharField(
        max_length=5, 
        widget=forms.TextInput(attrs={'placeholder': 'MM/YY'})
    )
    cvv = forms.CharField(
        max_length=3, 
        widget=forms.PasswordInput(attrs={'placeholder': 'CVV'})
    )

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'image']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'category', 'image']



class HomeServiceRequestForm(forms.Form):
    name = forms.CharField(max_length=100, label="Your Name")
    address = forms.CharField(widget=forms.Textarea, label="Service Address")
    phone = forms.CharField(max_length=20, label="Contact Number")

class HomeServiceDateForm(forms.Form):
    preferred_date = forms.DateField(widget=DateInput(attrs={'type': 'date'}), label="Select Service Date")

