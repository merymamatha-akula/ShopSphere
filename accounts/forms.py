from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm


class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                "placeholder": "Email Address"
            }
        )
    )

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "placeholder": "Username",
            "autocomplete": "off"
        })

        self.fields["email"].widget.attrs.update({
            "placeholder": "Email Address",
            "autocomplete": "off"
        })

        self.fields["password1"].widget.attrs.update({
            "placeholder": "Password",
            "autocomplete": "new-password"
        })

        self.fields["password2"].widget.attrs.update({
            "placeholder": "Confirm Password",
            "autocomplete": "new-password"
        })
from .models import UserProfile

class LoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({

            "placeholder": "Username",

            "autocomplete": "off"

        })

        self.fields["password"].widget.attrs.update({

            "placeholder": "Password",

            "autocomplete": "current-password"

        })

class ProfileForm(forms.ModelForm):

    class Meta:

        model = UserProfile

        fields = [
            "gender",
            "phone",
            "address",
            "city",
            "state",
            "pincode",
            "profile_picture",
        ]

        widgets = {

            "gender": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Phone Number"
                }
            ),

            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Address"
                }
            ),

            "city": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "City"
                }
            ),

            "state": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "State"
                }
            ),

            "pincode": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Pincode"
                }
            ),

            "profile_picture": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }