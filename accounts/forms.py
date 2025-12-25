from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'john@example.com', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--background); color: var(--foreground); font-size: 0.875rem;'}))
    first_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'John', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--background); color: var(--foreground); font-size: 0.875rem;'}))
    last_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Doe', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--background); color: var(--foreground); font-size: 0.875rem;'}))
    phone_number = forms.CharField(max_length=15, required=True, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+91 9876543210', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--background); color: var(--foreground); font-size: 0.875rem;'}))
    tier = forms.ChoiceField(choices=UserProfile.TIER_CHOICES, required=True, widget=forms.Select(attrs={'class': 'form-select', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--background); color: var(--foreground); font-size: 0.875rem;'}))
    referral_code = forms.CharField(max_length=10, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter referral code', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid var(--border); border-radius: var(--radius); background: var(--background); color: var(--foreground); font-size: 0.875rem;'}), help_text="Optional: Enter referrer's code")
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Choose a username', 'style': 'width: 100%; padding: 0.75rem; border: 1px solid #e2e8f0; border-radius: 0.5rem; background: #fafafa; color: #0a0a0a; font-size: 0.875rem;'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-input', 
            'placeholder': 'Create a password',
            'style': 'width: 100%; padding: 0.75rem; border: 1px solid #e2e8f0; border-radius: 0.5rem; background: #fafafa; color: #0a0a0a; font-size: 0.875rem;'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-input', 
            'placeholder': 'Confirm your password',
            'style': 'width: 100%; padding: 0.75rem; border: 1px solid #e2e8f0; border-radius: 0.5rem; background: #fafafa; color: #0a0a0a; font-size: 0.875rem;'
        })
    
    def clean_referral_code(self):
        referral_code = self.cleaned_data.get('referral_code')
        if referral_code:
            try:
                UserProfile.objects.get(referral_code=referral_code)
            except UserProfile.DoesNotExist:
                raise forms.ValidationError("Invalid referral code")
        return referral_code