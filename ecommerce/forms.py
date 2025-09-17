from django import forms
from django.contrib.auth.hashers import check_password, make_password
from .models import *


class Userregisterform(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = UserRegistration
        fields = ['username', 'email', 'password', 'phone']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
        }
class userloginform(forms.ModelForm):
    class Meta:
        model = UserRegistration
        fields = ['username', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }

    def validate_unique(self):
        # Skip the default unique checks for login
        pass


class EmailChangeForm(forms.ModelForm):

    class Meta:
        model = UserRegistration
        fields = ['email']

class Profileform(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['image']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'd-none', 'accept': 'image/*', 'id': 'image-input'})
        }
        labels = {
            'image': ''
        }
        
class addressform(forms.ModelForm):
    class Meta:
        model=Address_class
        fields='__all__'
        widgets={
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'locality': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.Select(attrs={'class': 'form-select w-100'}),
            'state': forms.Select(attrs={'class': 'form-select w-100', 'style': 'max-width:100%;'}),
            'pincode': forms.NumberInput(attrs={'class': 'form-control'}),
        }


        exclude=['user']
                