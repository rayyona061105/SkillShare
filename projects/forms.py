from django import forms
from .models import Project, User
from django.contrib.auth.forms import UserCreationForm

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'file', 'preview_image']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Название проекта'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'О чем ваш проект?'}),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
            'preview_image': forms.FileInput(attrs={'class': 'form-control'}),
        }

class SignUpForm(UserCreationForm):
    phone_number = forms.CharField(
        label="Номер телефона",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+996 ...'})
    )
    
    class Meta(UserCreationForm.Meta):
        model = User
        # Добавляем 'profile_picture' в кортеж полей
        fields = UserCreationForm.Meta.fields + (
            'role', 'bio', 'first_name', 'last_name', 'phone_number', 'profile_picture'
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.update({'class': 'form-control'})

class UserUpdateForm(forms.ModelForm):
    phone_number = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+996 XXX XX XX XX'})
    )
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'phone_number', 'bio', 'role', 'profile_picture']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'role': forms.Select(attrs={'class': 'form-control'}),
            # Виджет для картинки
            'profile_picture': forms.FileInput(attrs={'class': 'form-control'}),
        }
