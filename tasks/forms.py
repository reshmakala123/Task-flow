
from django import forms
from datetime import date


class TaskForm(forms.Form):

    title = forms.CharField(
        max_length=100,
        label="Task Title",
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter task title'
        })
    )

    description = forms.CharField(
        label="Description",
        widget=forms.Textarea(attrs={
            'placeholder': 'Enter task description'
        })
    )

    due_date = forms.DateField(
        label="Due Date",
        widget=forms.DateInput(attrs={
            'type': 'date'
        })
    )

    def clean_title(self):
        title = self.cleaned_data['title']

        if len(title) < 3:
            raise forms.ValidationError(
                "Title must contain at least 3 characters."
            )

        return title

    def clean_due_date(self):
        due_date = self.cleaned_data['due_date']

        if due_date < date.today():
            raise forms.ValidationError(
                "Due date cannot be in the past."
            )

        return due_date
