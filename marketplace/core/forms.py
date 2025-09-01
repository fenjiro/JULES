from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, SellerProfile

class SellerRegistrationForm(UserCreationForm):
    business_name = forms.CharField(max_length=255, help_text='Required.')
    email = forms.EmailField(max_length=254, help_text='Required. Inform a valid email address.')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'seller'
        if commit:
            user.save()
            SellerProfile.objects.create(
                user=user,
                business_name=self.cleaned_data['business_name']
            )
        return user
