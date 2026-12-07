from django import forms
from .models import HorasServicio

class HorasEstudianteForm(forms.ModelForm):
    class Meta:
        model = HorasServicio
        fields = ['actividad', 'horas_realizadas', 'fecha']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'actividad': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Describe brevemente la actividad realizada...'}),
            'horas_realizadas': forms.NumberInput(attrs={'min': 1, 'max': 24}),
        }