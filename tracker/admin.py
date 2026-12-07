from django.contrib import admin
from .models import Profile, Workout, WaterIntake, WeightRecord, Goal


admin.site.register(Profile)
admin.site.register(Workout)
admin.site.register(WaterIntake)
admin.site.register(WeightRecord)
admin.site.register(Goal)