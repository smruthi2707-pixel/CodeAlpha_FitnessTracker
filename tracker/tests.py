
from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

from .models import (
    Profile,
    Workout,
    WaterIntake,
    WeightRecord,
    Goal
)

from .forms import (
    WorkoutForm,
    WaterIntakeForm,
    WeightRecordForm
)

from .utils import calculate_calories
from .views import get_analytics_data

from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Profile
from .forms import VerifiedPasswordResetForm
from .tokens import email_verification_token


# ========================================
# FITPULSE AUTOMATED TESTS
# ========================================


class FitPulseTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.today = timezone.localdate()

        cls.user = User.objects.create_user(
            username="fitnessuser",
            password="TestPassword123!"
        )

        cls.other_user = User.objects.create_user(
            username="anotheruser",
            password="TestPassword456!"
        )

        Profile.objects.create(user=cls.user)

        Profile.objects.create(user=cls.other_user)

        cls.workout = Workout.objects.create(
            user=cls.user,
            workout_type="running",
            duration=30,
            calories_burned=252,
            date=cls.today
        )

        cls.water = WaterIntake.objects.create(
            user=cls.user,
            amount=500,
            date=cls.today
        )

        cls.weight = WeightRecord.objects.create(
            user=cls.user,
            weight=Decimal("60.00"),
            date=cls.today
        )

        cls.goal = Goal.objects.create(
            user=cls.user,
            title="Complete fitness challenge",
            target_date=cls.today + timedelta(days=7)
        )


    # ====================================
    # PUBLIC PAGES AND AUTHENTICATION
    # ====================================

    def test_home_page(self):

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)


    def test_about_page(self):

        response = self.client.get(reverse("about"))

        self.assertEqual(response.status_code, 200)


    def test_dashboard_requires_login(self):

        response = self.client.get(reverse("dashboard"))

        self.assertRedirects(
            response,
            reverse("login") + "?next=/dashboard/"
        )


    def test_valid_login(self):

        logged_in = self.client.login(
            username="fitnessuser",
            password="TestPassword123!"
        )

        self.assertTrue(logged_in)


    def test_invalid_login(self):

        logged_in = self.client.login(
            username="fitnessuser",
            password="wrongpassword"
        )

        self.assertFalse(logged_in)


    def test_authenticated_dashboard(self):

        self.client.force_login(self.user)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)


    # ====================================
    # WORKOUT TESTS
    # ====================================

    def test_add_workout(self):

        self.client.force_login(self.user)

        response = self.client.post(
            reverse("add_workout"),
            {
                "workout_type": "walking",
                "duration": 30,
                "date": self.today,
                "notes": "Test workout"
            }
        )

        self.assertRedirects(
            response,
            reverse("dashboard")
        )

        self.assertEqual(
            Workout.objects.filter(user=self.user).count(),
            2
        )


    def test_edit_workout(self):

        self.client.force_login(self.user)

        self.client.post(
            reverse("edit_workout", args=[self.workout.pk]),
            {
                "workout_type": "running",
                "duration": 45,
                "date": self.today,
                "notes": "Updated workout"
            }
        )

        self.workout.refresh_from_db()

        self.assertEqual(self.workout.duration, 45)


    def test_delete_workout(self):

        self.client.force_login(self.user)

        self.client.post(
            reverse("delete_workout", args=[self.workout.pk])
        )

        self.assertFalse(
            Workout.objects.filter(pk=self.workout.pk).exists()
        )


    def test_calorie_calculation(self):

        calories = calculate_calories(
            "running", 30, 60
        )

        self.assertAlmostEqual(calories, 252.0)


    def test_calories_without_weight(self):

        calories = calculate_calories(
            "running", 30, None
        )

        self.assertIsNone(calories)


    def test_invalid_workout_duration(self):

        form = WorkoutForm(data={
            "workout_type": "running",
            "duration": 0,
            "date": self.today
        })

        self.assertFalse(form.is_valid())

        self.assertIn("duration", form.errors)


    def test_future_workout_date(self):

        form = WorkoutForm(data={
            "workout_type": "walking",
            "duration": 30,
            "date": self.today + timedelta(days=1)
        })

        self.assertFalse(form.is_valid())

        self.assertIn("date", form.errors)


    # ====================================
    # HYDRATION TESTS
    # ====================================

    def test_quick_add_water(self):

        self.client.force_login(self.user)

        response = self.client.post(
            reverse("quick_add_water", args=[250])
        )

        self.assertRedirects(
            response,
            reverse("dashboard")
        )

        self.assertTrue(
            WaterIntake.objects.filter(
                user=self.user,
                amount=250,
                date=self.today
            ).exists()
        )


    def test_quick_add_requires_post(self):

        self.client.force_login(self.user)

        response = self.client.get(
            reverse("quick_add_water", args=[250])
        )

        self.assertEqual(response.status_code, 405)


    def test_invalid_water_amount(self):

        form = WaterIntakeForm(data={
            "amount": 0,
            "date": self.today
        })

        self.assertFalse(form.is_valid())

        self.assertIn("amount", form.errors)


    # ====================================
    # WEIGHT TESTS
    # ====================================

    def test_add_weight(self):

        self.client.force_login(self.user)

        response = self.client.post(
            reverse("add_weight"),
            {
                "weight": "61.25",
                "date": self.today
            }
        )

        self.assertRedirects(
            response,
            reverse("dashboard")
        )

        self.assertTrue(
            WeightRecord.objects.filter(
                user=self.user,
                weight=Decimal("61.25")
            ).exists()
        )


    def test_invalid_weight(self):

        form = WeightRecordForm(data={
            "weight": "-10",
            "date": self.today
        })

        self.assertFalse(form.is_valid())

        self.assertIn("weight", form.errors)


    # ====================================
    # FITNESS GOAL TESTS
    # ====================================

    def test_complete_goal(self):

        self.client.force_login(self.user)

        self.client.post(
            reverse("toggle_goal", args=[self.goal.pk])
        )

        self.goal.refresh_from_db()

        self.assertTrue(self.goal.is_completed)


    def test_reopen_goal(self):

        self.client.force_login(self.user)

        self.goal.is_completed = True

        self.goal.save()

        self.client.post(
            reverse("toggle_goal", args=[self.goal.pk])
        )

        self.goal.refresh_from_db()

        self.assertFalse(self.goal.is_completed)


    # ====================================
    # SECURITY AND DATA ISOLATION
    # ====================================

    def test_other_user_cannot_edit_workout(self):

        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse("edit_workout", args=[self.workout.pk])
        )

        self.assertEqual(response.status_code, 404)


    def test_other_user_cannot_delete_workout(self):

        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse("delete_workout", args=[self.workout.pk])
        )

        self.assertEqual(response.status_code, 404)

        self.assertTrue(
            Workout.objects.filter(pk=self.workout.pk).exists()
        )


    def test_other_user_cannot_edit_water(self):

        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse("edit_water", args=[self.water.pk])
        )

        self.assertEqual(response.status_code, 404)


    def test_other_user_cannot_edit_weight(self):

        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse("edit_weight", args=[self.weight.pk])
        )

        self.assertEqual(response.status_code, 404)


    def test_other_user_cannot_toggle_goal(self):

        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse("toggle_goal", args=[self.goal.pk])
        )

        self.assertEqual(response.status_code, 404)

        self.goal.refresh_from_db()

        self.assertFalse(self.goal.is_completed)


    # ====================================
    # ANALYTICS TESTS
    # ====================================

    def test_analytics_dataset_length(self):

        data = get_analytics_data(self.user)

        for key in ["labels", "workouts", "water", "weight"]:

            self.assertEqual(len(data[key]), 30)


    def test_analytics_values(self):

        data = get_analytics_data(self.user)

        self.assertEqual(data["workouts"][-1], 30)

        self.assertEqual(data["water"][-1], 500)

        self.assertEqual(data["weight"][-1], 60.0)


    def test_analytics_user_isolation(self):

        data = get_analytics_data(self.other_user)

        self.assertEqual(sum(data["workouts"]), 0)

        self.assertEqual(sum(data["water"]), 0)

        self.assertTrue(
            all(value is None for value in data["weight"])
        )


    def test_dashboard_statistics(self):

        self.client.force_login(self.user)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(
            response.context["total_workouts"], 1
        )

        self.assertEqual(
            response.context["total_duration"], 30
        )

        self.assertEqual(
            response.context["total_water"], 500
        )

class EmailVerificationTests(TestCase):

    def setUp(self):

        self.password = 'FitPulseTest@2026'

        self.user = User.objects.create_user(
            username='verification_user',
            email='verification@example.com',
            password=self.password,
        )

        self.profile = Profile.objects.create(
            user=self.user
        )

    def mark_verified(self):

        self.profile.email_verified = True
        self.profile.verified_email = self.user.email
        self.profile.verification_pending = False
        self.profile.save()

    def test_unverified_username_login(self):

        user = authenticate(
            username=self.user.username,
            password=self.password,
        )

        self.assertEqual(user, self.user)

    def test_unverified_email_login_rejected(self):

        user = authenticate(
            username=self.user.email,
            password=self.password,
        )

        self.assertIsNone(user)

    def test_verified_email_login(self):

        self.mark_verified()

        user = authenticate(
            username=self.user.email,
            password=self.password,
        )

        self.assertEqual(user, self.user)

    def test_inactive_account_login_rejected(self):

        self.user.is_active = False
        self.user.save()

        user = authenticate(
            username=self.user.username,
            password=self.password,
        )

        self.assertIsNone(user)

    def test_unverified_password_reset_rejected(self):

        form = VerifiedPasswordResetForm()

        users = list(
            form.get_users(self.user.email)
        )

        self.assertEqual(users, [])

    def test_verified_password_reset_allowed(self):

        self.mark_verified()

        form = VerifiedPasswordResetForm()

        users = list(
            form.get_users(self.user.email)
        )

        self.assertEqual(users, [self.user])

    def test_verification_token_valid(self):

        token = email_verification_token.make_token(
            self.user
        )

        self.assertTrue(
            email_verification_token.check_token(
                self.user, token
            )
        )

    def test_token_invalid_after_verification(self):

        token = email_verification_token.make_token(
            self.user
        )

        self.mark_verified()

        self.assertFalse(
            email_verification_token.check_token(
                self.user, token
            )
        )