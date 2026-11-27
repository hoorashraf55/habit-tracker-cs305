from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Habit


class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ["name"]
        widgets = {"name": forms.TextInput(attrs={"placeholder": "e.g. Read 20 pages", "maxlength": 100})}

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Habit name cannot be empty.")
        if self.user and Habit.objects.filter(user=self.user, name__iexact=name).exists():
            raise forms.ValidationError("You already have a habit with this name.")
        return name


class RegisterForm(UserCreationForm):
    """Django's built-in registration form (password hashing + validators)."""