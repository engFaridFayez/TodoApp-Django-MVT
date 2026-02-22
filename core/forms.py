from django import forms

from core.models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('title','description','status','due_date')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-amber-500 focus:outline-none'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-amber-500 focus:outline-none'
            }),
            'status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-amber-500 focus:outline-none'
            }),
            'due_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-amber-500 focus:outline-none'
            })
        }