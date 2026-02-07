from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'student_id', 'program', 'courses']
        widgets = {
            'courses': forms.CheckboxSelectMultiple(),
        }
        labels = {
            'name': 'Full Name',
            'student_id': 'ID Number',
            'program': 'Degree Program',
        }