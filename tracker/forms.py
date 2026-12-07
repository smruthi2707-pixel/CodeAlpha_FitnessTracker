from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone
from django.contrib.auth.forms import AuthenticationForm
from .models import (
    Workout,
    WaterIntake,
    Profile,
    WeightRecord,
    Goal
)
from django.contrib.auth.forms import PasswordResetForm
from django.db.models import F


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )

        return email

class WorkoutForm(forms.ModelForm):

    class Meta:
        model = Workout

        fields = [
            'workout_type',
            'duration',
            'date',
            'notes',
        ]

        labels = {
            'workout_type': 'Workout Type',
            'duration': 'Duration (minutes)',
            'date': 'Workout Date',
            'notes': 'Notes (optional)',
        }

        widgets = {
            'date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'
            ),

            'duration': forms.NumberInput(
                attrs={
                    'min': 1,
                    'placeholder': 'Enter duration in minutes'
                }
            ),

            'notes': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'How was your workout?'
                }
            ),
        }

    def clean_date(self):

        date = self.cleaned_data['date']

        if date > timezone.localdate():
            raise forms.ValidationError(
                'Workout date cannot be in the future.'
            )

        return date

class WaterIntakeForm(forms.ModelForm):

    class Meta:

        model = WaterIntake

        fields = [
            'amount',
            'date',
        ]

        labels = {
            'amount': 'Water Intake (ml)',
            'date': 'Date',
        }

        widgets = {
            'amount': forms.NumberInput(
                attrs={
                    'min': 1,
                    'placeholder': 'Enter amount in ml'
                }
            ),

            'date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'
            ),
        }

    def clean_date(self):

        date = self.cleaned_data['date']

        if date > timezone.localdate():

            raise forms.ValidationError(
                'Water intake date cannot be in the future.'
            )

        return date

class WaterGoalForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = [
            'daily_water_goal',
        ]

        labels = {
            'daily_water_goal': 'Daily Water Goal (ml)',
        }

        widgets = {
            'daily_water_goal': forms.NumberInput(
                attrs={
                    'min': 1,
                    'placeholder': 'Enter your daily water goal'
                }
            ),
        }

class WeightRecordForm(forms.ModelForm):

    class Meta:

        model = WeightRecord

        fields = [
            'weight',
            'date',
        ]

        labels = {
            'weight': 'Body Weight (kg)',
            'date': 'Date',
        }

        widgets = {
            'weight': forms.NumberInput(
                attrs={
                    'min': '0.01',
                    'step': '0.01',
                    'placeholder': 'Enter weight in kg'
                }
            ),

            'date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'
            ),
        }

    def clean_date(self):

        date = self.cleaned_data['date']

        if date > timezone.localdate():

            raise forms.ValidationError(
                'Weight record date cannot be in the future.'
            )

        return date

class GoalForm(forms.ModelForm):

    class Meta:

        model = Goal

        fields = [
            'title',
            'description',
            'target_date',
        ]

        labels = {
            'title': 'Goal Title',
            'description': 'Description (optional)',
            'target_date': 'Target Date',
        }

        widgets = {

            'title': forms.TextInput(
                attrs={
                    'placeholder': 'Enter your fitness goal'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Describe your goal'
                }
            ),

            'target_date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'
            ),
        }

    def clean_target_date(self):

        target_date = self.cleaned_data['target_date']

        if target_date < timezone.localdate():

            if not self.instance.pk or target_date != self.instance.target_date:

                raise forms.ValidationError(
                    'Target date cannot be in the past.'
                )

        return target_date

class EmailOrUsernameLoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Username or Email",
        max_length=254,
        widget=forms.TextInput(
            attrs={
                'autofocus': True,
                'placeholder': 'Enter username or email',
                'autocomplete': 'username',
            }
        ),
    )

class VerifiedPasswordResetForm(PasswordResetForm):

    def get_users(self, email):

        users = super().get_users(email)

        for user in users:

            if Profile.objects.filter(
                user=user,
                email_verified=True,
                verified_email__iexact=email,
            ).exists():

                yield user