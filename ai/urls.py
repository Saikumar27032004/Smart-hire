from django.urls import path
from . import views


urlpatterns = [
    path(
        "recommendations/",
        views.job_recommendations,
        name="job_recommendations"
    ),
]