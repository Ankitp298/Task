from django import forms
from django.forms import ValidationError
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate
from accounts.models import CustomUser, Profile

class RegisterForm(UserCreationForm):

    class Meta:
        model = CustomUser
        fields = ['username','email','password1','password2']

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not email:
            raise ValidationError("Email is required.")

        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError("Email already exists.")

        return email

class LoginForm(forms.Form):
    email = forms.EmailField(required=False,
        widget=forms.EmailInput(attrs={"class": "form-control"})
    )
    password = forms.CharField(required=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if not email:
            raise ValidationError("Email is required.")
        if not password:
            raise ValidationError("Password is required.")

        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise ValidationError("Invalid email or password.")

            self.user = user

        return cleaned_data

    def get_user(self):
        return self.user
    

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio", "avatar"]