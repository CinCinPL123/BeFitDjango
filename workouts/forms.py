from django import forms
from .models import ExerciseType, Session, Exercise

class ExerciseTypeForm(forms.ModelForm):
    class Meta:
        model = ExerciseType
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input'}),
        }

class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['start_time', 'end_time']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'input'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'input'}),
        }

class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = ['session', 'exercise_type', 'weight', 'series', 'repetitions']
        widgets = {
            'session': forms.Select(attrs={'class': 'input'}),
            'exercise_type': forms.Select(attrs={'class': 'input'}),
            'weight': forms.NumberInput(attrs={'class': 'input'}),
            'series': forms.NumberInput(attrs={'class': 'input'}),
            'repetitions': forms.NumberInput(attrs={'class': 'input'}),
        }
