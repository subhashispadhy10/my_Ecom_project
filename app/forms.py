from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm,PasswordChangeForm
from django.contrib.auth import password_validation
from . models import Customer

class CustomerRegistrationForm(UserCreationForm):
    email=forms.EmailField(required=True,widget=forms.EmailInput(attrs={
        'class':'form-control',
         'id':'inputEmail4',
         'placeholder':'Enter the email'
    }))
    password1=forms.CharField(label='password',widget=forms.PasswordInput(attrs={
        'class':'form-control',
         'id':'inputpassword1',
         'placeholder':'Enter the password'
    }))
    password2=forms.CharField(label='confirm password',widget=forms.PasswordInput(attrs={
        'class':'form-control',
        'id':'inputpassword2',
        'placeholder':'confirm password'
    }))

class Meta:
    model=User
    fields=['username','email','password1','password2']
    widgets={
        'username':forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter your username'
        })
    }


class login_form(AuthenticationForm):
    username=forms.CharField(label="usename",widget=forms.TextInput(attrs={
        'class':'form-control',
         
         'placeholder':'Enter the username'
    }))
    password=forms.CharField(label="password",widget=forms.PasswordInput(attrs={
        'class':'form-control',
         
         'placeholder':'Enter the password'
    }))

class ChangePasswordForm(PasswordChangeForm):
    old_password=forms.CharField(label="old password",strip=False,widget=forms.PasswordInput(attrs={
        'class':'form-control',
        'placeholder':'Enter the old password'
    }))
    new_password1=forms.CharField(label="new password1",strip=False,widget=forms.PasswordInput(attrs={
        'class':'form-control',
        'placeholder':'Enter the new password'
    }))
    help_text=password_validation.password_validators_help_text_html()
    new_password2=forms.CharField(label='new password2',strip=False,widget=forms.PasswordInput(attrs={
        'class':'form-control',
        'placeholder':'confirm the password'
    }))


class CustomerProfileForm(forms.ModelForm):
    class Meta:
        model=Customer
        fields=['name','locality','city','zip','state']
        widgets={'name':forms.TextInput(attrs={
            'class':'form-control'
        }),
        'locality':forms.TextInput(attrs={
            'class':'form-control'
        }),
        'city':forms.TextInput(attrs={
            'class':'form-control'
        }),
        'zip':forms.NumberInput(attrs={
            'class':'form-control'
        }),
        'state':forms.Select(attrs={
            'class':'form-control'
        })

        }
