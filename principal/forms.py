from django import forms
from .models import HorasServicio


class HorasEstudianteForm(forms.ModelForm):

  class Meta:
    model = HorasServicio
    fields = ['actividad', 'horas_realizadas', 'fecha']
    widgets = {
        'fecha': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        'actividad': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        'horas_realizadas': forms.NumberInput(attrs={'class': 'form-control'}),
    }