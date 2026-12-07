from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Sum
from django.views.decorators.http import require_POST
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.http import (
    urlsafe_base64_encode,
    urlsafe_base64_decode,
)

from .tokens import email_verification_token

from .forms import (
    RegisterForm,
    WorkoutForm,
    WaterIntakeForm,
    WaterGoalForm,
    WeightRecordForm,
    GoalForm
)
from .models import (
    Profile,
    Workout,
    WeightRecord,
    WaterIntake,
    Goal
)
from .utils import calculate_calories


def home(request):
    return render(request, 'tracker/home.html')


def about(request):
    return render(request, 'tracker/about.html')

def send_verification_email(request, user):

    uid = urlsafe_base64_encode(force_bytes(user.pk))

    token = email_verification_token.make_token(user)

    verification_url = request.build_absolute_uri(
        reverse(
            'verify_email',
            kwargs={
                'uidb64': uid,
                'token': token,
            }
        )
    )

    context = {
        'user': user,
        'verification_url': verification_url,
    }

    subject = render_to_string(
        'tracker/email_verification_subject.txt',
        context
    ).strip()

    message = render_to_string(
        'tracker/email_verification.html',
        context
    )

    return send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently=False,
    )
def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user = form.save(commit=False)
                user.is_active = False
                user.save()

                Profile.objects.create(
    user=user,
    email_verified=False,
    verification_pending=True
)


            try:
                sent = send_verification_email(request, user)

                if sent != 1:
                    return render(
                        request,
                        'tracker/verification_pending.html',
                        {'email_failed': True}
                    )

            except Exception:
                return render(
                    request,
                    'tracker/verification_pending.html',
                    {'email_failed': True}
                )

            return redirect('verification_pending')

    else:
        form = RegisterForm()

    return render(
        request,
        'tracker/register.html',
        {'form': form}
    )

def verification_pending(request):

    return render(
        request,
        'tracker/verification_pending.html'
    )


def verify_email(request, uidb64, token):

    User = get_user_model()

    try:
        uid = force_str(
            urlsafe_base64_decode(uidb64)
        )

        user = User.objects.get(pk=uid)
        profile = Profile.objects.get(user=user)

    except (
        TypeError,
        ValueError,
        OverflowError,
        User.DoesNotExist,
        Profile.DoesNotExist,
    ):
        return render(
            request,
            'tracker/verification_failed.html'
        )

    already_verified = (
        profile.email_verified
        and profile.verified_email.lower() == user.email.lower()
    )

    eligible = (
        user.is_active
        or profile.verification_pending
    )

    if (
        not user.email
        or already_verified
        or not eligible
        or not email_verification_token.check_token(user, token)
    ):
        return render(
            request,
            'tracker/verification_failed.html'
        )

    if request.method == 'POST':

        password = request.POST.get('password', '')

        if not user.check_password(password):

            return render(
                request,
                'tracker/verification_confirm.html',
                {'error': 'Incorrect password. Please try again.'}
            )

        with transaction.atomic():

            user.is_active = True
            user.save(update_fields=['is_active'])

            profile.email_verified = True
            profile.verification_pending = False
            profile.verified_email = user.email

            profile.save(update_fields=[
                'email_verified',
                'verification_pending',
                'verified_email',
            ])

        return render(
            request,
            'tracker/verification_success.html'
        )

    return render(
        request,
        'tracker/verification_confirm.html'
    )
def resend_verification(request):

    if request.method == 'POST':

        email = request.POST.get(
            'email', ''
        ).strip().lower()

        password = request.POST.get('password', '')

        User = get_user_model()

        user = User.objects.filter(
            email__iexact=email,
            is_active=False,
            profile__verification_pending=True,
            profile__email_verified=False,
        ).first()

        if user is not None:

            if user.check_password(password):

                try:
                    send_verification_email(request, user)

                except Exception:
                    pass

        return render(
            request,
            'tracker/resend_verification.html',
            {'submitted': True}
        )

    return render(
        request,
        'tracker/resend_verification.html'
    )

@login_required
def verify_existing_account(request):

    user = request.user

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    if (
        profile.email_verified
        and profile.verified_email.lower() == user.email.lower()
        and user.email
    ):
        return render(
            request,
            'tracker/verification_success.html'
        )

    if request.method == 'POST':

        password = request.POST.get('password', '')

        if not user.check_password(password):

            return render(
                request,
                'tracker/verify_existing_account.html',
                {'error': 'Incorrect password.'}
            )

        if not user.email:

            return render(
                request,
                'tracker/verify_existing_account.html',
                {'error': 'No email address is registered.'}
            )

        try:
            sent = send_verification_email(request, user)

            if sent == 1:
                return redirect('verification_pending')

        except Exception:
            pass

        return render(
            request,
            'tracker/verify_existing_account.html',
            {'error': 'Unable to send email. Please try again.'}
        )

    return render(
        request,
        'tracker/verify_existing_account.html'
    )

def get_analytics_data(user):

    today = timezone.localdate()

    start_date = today - timedelta(days=29)

    dates = [
        start_date + timedelta(days=i)
        for i in range(30)
    ]

    # Retrieve daily workout duration

    workout_data = Workout.objects.filter(
        user=user,
        date__range=(start_date, today)
    ).values('date').annotate(
        total=Sum('duration')
    )

    workout_map = {
        item['date']: item['total']
        for item in workout_data
    }

    # Retrieve daily water intake

    water_data = WaterIntake.objects.filter(
        user=user,
        date__range=(start_date, today)
    ).values('date').annotate(
        total=Sum('amount')
    )

    water_map = {
        item['date']: item['total']
        for item in water_data
    }

    # Retrieve weight measurements

    weight_data = WeightRecord.objects.filter(
        user=user,
        date__range=(start_date, today)
    ).order_by('date', 'created_at', 'pk')

    weight_map = {
        record.date: float(record.weight)
        for record in weight_data
    }

    # Prepare chart datasets

    analytics_data = {
        'labels': [
            date.strftime('%d %b')
            for date in dates
        ],

        'workouts': [
            workout_map.get(date, 0)
            for date in dates
        ],

        'water': [
            water_map.get(date, 0)
            for date in dates
        ],

        'weight': [
            weight_map.get(date, None)
            for date in dates
        ],
    }

    return analytics_data



@login_required
def dashboard(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    today = timezone.localdate()

    # Workout statistics

    workouts = Workout.objects.filter(
        user=request.user
    )

    total_workouts = workouts.count()

    total_duration = workouts.aggregate(
        total=Sum('duration')
    )['total'] or 0

    total_calories = workouts.aggregate(
        total=Sum('calories_burned')
    )['total']

    # Water intake statistics

    today_water = WaterIntake.objects.filter(
        user=request.user,
        date=today
    )

    total_water = today_water.aggregate(
        total=Sum('amount')
    )['total'] or 0

    water_goal = profile.daily_water_goal

    remaining_water = max(
        0,
        water_goal - total_water
    )

    water_percentage = round(
        (total_water / water_goal) * 100
    ) if water_goal > 0 else 0

    water_progress = min(
        water_percentage,
        100
    )

    # Weight tracking statistics

    weight_records = WeightRecord.objects.filter(
        user=request.user
    ).order_by('date', 'created_at', 'pk')

    total_weight_records = weight_records.count()

    first_weight = weight_records.first()

    latest_weight = weight_records.last()

    weight_change = None

    if first_weight and latest_weight:

        weight_change = (
            latest_weight.weight - first_weight.weight
        )

    # Fitness goal statistics

    goals = Goal.objects.filter(
        user=request.user
    )

    total_goals = goals.count()

    completed_goals = goals.filter(
        is_completed=True
    ).count()

    pending_goals = goals.filter(
        is_completed=False,
        target_date__gte=today
    ).count()

    overdue_goals = goals.filter(
        is_completed=False,
        target_date__lt=today
    ).count()

    goal_percentage = round(
        (completed_goals / total_goals) * 100
    ) if total_goals > 0 else 0
    analytics_data = get_analytics_data(request.user)

    analytics_data['water_goal'] = water_goal

    return render(request, 'tracker/dashboard.html', {

        'profile': profile,

        'total_workouts': total_workouts,
        'total_duration': total_duration,
        'total_calories': total_calories,

        'total_water': total_water,
        'water_goal': water_goal,
        'remaining_water': remaining_water,
        'water_percentage': water_percentage,
        'water_progress': water_progress,

        'total_weight_records': total_weight_records,
        'first_weight': first_weight,
        'latest_weight': latest_weight,
        'weight_change': weight_change,

        'total_goals': total_goals,
        'completed_goals': completed_goals,
        'pending_goals': pending_goals,
        'overdue_goals': overdue_goals,
        'goal_percentage': goal_percentage,


        'analytics_data': analytics_data,

    })


@login_required
def add_workout(request):

    if request.method == 'POST':

        form = WorkoutForm(request.POST)

        if form.is_valid():

            workout = form.save(commit=False)

            workout.user = request.user

            latest_weight = WeightRecord.objects.filter(
                user=request.user,
                date__lte=workout.date
            ).order_by('-date', '-created_at', '-pk').first()

            weight = (
                latest_weight.weight
                if latest_weight
                else None
            )

            workout.calories_burned = calculate_calories(
                workout.workout_type,
                workout.duration,
                weight
            )

            workout.save()

            return redirect('dashboard')

    else:

        form = WorkoutForm(
            initial={'date': timezone.localdate()}
        )

    return render(request, 'tracker/add_workout.html', {
        'form': form
    })

@login_required
def workout_list(request):

    workouts = Workout.objects.filter(
        user=request.user
    ).order_by('-date', '-created_at', '-pk')

    return render(request, 'tracker/workout_list.html', {
        'workouts': workouts
    })  

@login_required
def edit_workout(request, pk):

    workout = get_object_or_404(
        Workout,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = WorkoutForm(
            request.POST,
            instance=workout
        )

        if form.is_valid():

            workout = form.save(commit=False)

            latest_weight = WeightRecord.objects.filter(
                user=request.user,
                date__lte=workout.date
            ).order_by('-date', '-created_at', '-pk').first()

            weight = (
                latest_weight.weight
                if latest_weight
                else None
            )

            workout.calories_burned = calculate_calories(
                workout.workout_type,
                workout.duration,
                weight
            )

            workout.save()

            return redirect('workout_list')

    else:

        form = WorkoutForm(instance=workout)

    return render(request, 'tracker/edit_workout.html', {
        'form': form,
        'workout': workout
    })

@login_required
def delete_workout(request, pk):

    workout = get_object_or_404(
        Workout,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        workout.delete()

        return redirect('workout_list')

    return render(request, 'tracker/delete_workout.html', {
        'workout': workout
    })

@login_required
def add_water(request):

    if request.method == 'POST':

        form = WaterIntakeForm(request.POST)

        if form.is_valid():

            water = form.save(commit=False)

            water.user = request.user

            water.save()

            return redirect('dashboard')

    else:

        form = WaterIntakeForm(
            initial={'date': timezone.localdate()}
        )

    return render(request, 'tracker/add_water.html', {
        'form': form
    })

@login_required
def water_list(request):

    water_entries = WaterIntake.objects.filter(
        user=request.user
    ).order_by('-date', '-created_at', '-pk')

    return render(request, 'tracker/water_list.html', {
        'water_entries': water_entries
    })

@login_required
def edit_water(request, pk):

    water = get_object_or_404(
        WaterIntake,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = WaterIntakeForm(
            request.POST,
            instance=water
        )

        if form.is_valid():

            form.save()

            return redirect('water_list')

    else:

        form = WaterIntakeForm(instance=water)

    return render(request, 'tracker/edit_water.html', {
        'form': form,
        'water': water
    })


@login_required
def delete_water(request, pk):

    water = get_object_or_404(
        WaterIntake,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        water.delete()

        return redirect('water_list')

    return render(request, 'tracker/delete_water.html', {
        'water': water
    })

@login_required
def edit_water_goal(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form = WaterGoalForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    else:

        form = WaterGoalForm(instance=profile)

    return render(request, 'tracker/edit_water_goal.html', {
        'form': form
    })
@login_required
@require_POST
def quick_add_water(request, amount):

    allowed_amounts = [100, 250, 500]

    if amount not in allowed_amounts:

        return redirect('dashboard')

    WaterIntake.objects.create(
        user=request.user,
        amount=amount,
        date=timezone.localdate()
    )

    return redirect('dashboard')

@login_required
def add_weight(request):

    if request.method == 'POST':

        form = WeightRecordForm(request.POST)

        if form.is_valid():

            weight_record = form.save(commit=False)

            weight_record.user = request.user

            weight_record.save()

            return redirect('dashboard')

    else:

        form = WeightRecordForm(
            initial={'date': timezone.localdate()}
        )

    return render(request, 'tracker/add_weight.html', {
        'form': form
    })

@login_required
def weight_list(request):

    weight_records = WeightRecord.objects.filter(
        user=request.user
    ).order_by('-date', '-created_at', '-pk')

    return render(request, 'tracker/weight_list.html', {
        'weight_records': weight_records
    })


@login_required
def edit_weight(request, pk):

    weight_record = get_object_or_404(
        WeightRecord,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = WeightRecordForm(
            request.POST,
            instance=weight_record
        )

        if form.is_valid():

            form.save()

            return redirect('weight_list')

    else:

        form = WeightRecordForm(instance=weight_record)

    return render(request, 'tracker/edit_weight.html', {
        'form': form,
        'weight_record': weight_record
    })


@login_required
def delete_weight(request, pk):

    weight_record = get_object_or_404(
        WeightRecord,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        weight_record.delete()

        return redirect('weight_list')

    return render(request, 'tracker/delete_weight.html', {
        'weight_record': weight_record
    })
@login_required
def add_goal(request):

    if request.method == 'POST':

        form = GoalForm(request.POST)

        if form.is_valid():

            goal = form.save(commit=False)

            goal.user = request.user

            goal.is_completed = False

            goal.save()

            return redirect('dashboard')

    else:

        form = GoalForm(
            initial={
                'target_date': timezone.localdate()
            }
        )

    return render(request, 'tracker/add_goal.html', {
        'form': form
    })

@login_required
def goal_list(request):

    goals = Goal.objects.filter(
        user=request.user
    ).order_by('is_completed', 'target_date', '-created_at')

    return render(request, 'tracker/goal_list.html', {
        'goals': goals,
        'today': timezone.localdate()
    })


@login_required
def edit_goal(request, pk):

    goal = get_object_or_404(
        Goal,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = GoalForm(
            request.POST,
            instance=goal
        )

        if form.is_valid():

            form.save()

            return redirect('goal_list')

    else:

        form = GoalForm(instance=goal)

    return render(request, 'tracker/edit_goal.html', {
        'form': form,
        'goal': goal
    })


@login_required
def delete_goal(request, pk):

    goal = get_object_or_404(
        Goal,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        goal.delete()

        return redirect('goal_list')

    return render(request, 'tracker/delete_goal.html', {
        'goal': goal
    })


@login_required
@require_POST
def toggle_goal(request, pk):

    goal = get_object_or_404(
        Goal,
        pk=pk,
        user=request.user
    )

    goal.is_completed = not goal.is_completed

    goal.save(update_fields=['is_completed'])

    return redirect('goal_list')