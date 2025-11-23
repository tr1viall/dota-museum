from django import forms
from .models import Profile

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'favorite_hero', 'dota_experience', 'avatar']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'favorite_hero': forms.TextInput(attrs={'class': 'form-control'}),
            'dota_experience': forms.NumberInput(attrs={'class': 'form-control'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'bio': 'Биография',
            'favorite_hero': 'Любимый герой',
            'dota_experience': 'Опыт в Dota (лет)',
            'avatar': 'Аватар',
        }