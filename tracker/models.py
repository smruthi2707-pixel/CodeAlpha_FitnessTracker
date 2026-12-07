from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal


class Profile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    height = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1)]
    )

    daily_water_goal = models.PositiveIntegerField(
        default=2000,
        validators=[MinValueValidator(1)]
    )

    email_verified = models.BooleanField(default=False)

    verification_pending = models.BooleanField(default=False)

    verified_email = models.EmailField(blank=True, default='')

    def __str__(self):
        return self.user.username
    
class Workout(models.Model):

    WORKOUT_CHOICES = [
        ('walking', 'Walking'),
        ('running', 'Running'),
        ('cycling', 'Cycling'),
        ('swimming', 'Swimming'),
        ('yoga', 'Yoga'),
        ('strength', 'Strength Training'),
        ('cardio', 'Cardio'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    workout_type = models.CharField(
        max_length=20,
        choices=WORKOUT_CHOICES
    )

    duration = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    calories_burned = models.FloatField(
    null=True,
    blank=True,
    validators=[MinValueValidator(0)]
)
    date = models.DateField()

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_workout_type_display()}"


class WaterIntake(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    amount = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.amount} ml"


class WeightRecord(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )

    date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.weight} kg"
    
class Goal(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    target_date = models.DateField()

    is_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.title}"