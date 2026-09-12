from django.urls import path
from . import views


urlpatterns = [

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'login/',
        views.user_login,
        name='login'
    ),

    path(
        'logout/',
        views.user_logout,
        name='logout'
    ),
    path(
    'dashboard/',
    views.dashboard,
    name='dashboard'
),
path('profile/', views.profile, name='profile'),
path(
    'my-applications/',
    views.my_applications,
    name='my_applications'
),
path(
    'recruiter-applications/',
    views.recruiter_applications,
    name='recruiter_applications'
),
path('logout/', views.user_logout, name='logout'),

]