from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='tracker/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('workouts/', views.workout_list, name='workout_list'),

    path('workouts/add/', views.add_workout, name='add_workout'),

    path('workouts/<int:pk>/edit/', views.edit_workout, name='edit_workout'),

    path('workouts/<int:pk>/delete/', views.delete_workout, name='delete_workout'),

    path('water/', views.water_list, name='water_list'),

path('water/add/', views.add_water, name='add_water'),

path('water/<int:pk>/edit/', views.edit_water, name='edit_water'),

path('water/<int:pk>/delete/', views.delete_water, name='delete_water'),
path('water/goal/', views.edit_water_goal, name='edit_water_goal'),
path(
    'water/quick-add/<int:amount>/',
    views.quick_add_water,
    name='quick_add_water'
),

path('weight/', views.weight_list, name='weight_list'),

path('weight/add/', views.add_weight, name='add_weight'),

path('weight/<int:pk>/edit/', views.edit_weight, name='edit_weight'),

path('weight/<int:pk>/delete/', views.delete_weight, name='delete_weight'),
path('goals/', views.goal_list, name='goal_list'),

path('goals/add/', views.add_goal, name='add_goal'),

path('goals/<int:pk>/edit/', views.edit_goal, name='edit_goal'),

path('goals/<int:pk>/delete/', views.delete_goal, name='delete_goal'),

path('goals/<int:pk>/toggle/', views.toggle_goal, name='toggle_goal'),
]