from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import HorasServicio


class HorasEstudianteForm(forms.ModelForm):
    class Meta:
        model = HorasServicio
        fields = ['actividad', 'horas_realizadas', 'fecha']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
        }


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label='Correo electrónico'
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': 'Nombre de usuario',
        }

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'Este correo electrónico ya está registrado.'
            )

        return email

    def save(self, commit=True):
        usuario = super().save(commit=False)
        usuario.email = self.cleaned_data['email']

        if commit:
            usuario.save()

        return usuario