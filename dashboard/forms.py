from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full p-2 rounded bg-gray-600 border border-gray-500 text-white', 'placeholder': 'Vazifa nomi...'}),
            'category': forms.Select(attrs={'class': 'w-full p-2 rounded bg-gray-600 border border-gray-500 text-white'}),
        }