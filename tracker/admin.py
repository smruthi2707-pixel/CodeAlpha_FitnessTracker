from django.contrib import admin
from .models import Profile, Workout, WaterIntake, WeightRecord, Goal

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'height',
        'daily_water_goal',
        'email_verified',
        'verification_pending',
        'verified_email',
    )

    list_filter = (
        'email_verified',
        'verification_pending',
    )

    search_fields = (
        'user__username',
        'user__email',
    )

    readonly_fields = (
        'email_verified',
        'verified_email',
    )
admin.site.register(Workout)
admin.site.register(WaterIntake)
admin.site.register(WeightRecord)
admin.site.register(Goal)