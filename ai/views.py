
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from jobs.models import Job

from .nlp_utils import (
    extract_text_from_pdf,
    recommend_database_jobs
)


@login_required
def job_recommendations(request):

    profile = request.user.profile

    # Check whether resume is uploaded
    if not profile.resume:

        return render(
            request,
            "ai/recommendations.html",
            {
                "recommendations": [],
                "error": "Please upload your resume first."
            }
        )


    # Extract text from resume
    resume_text = extract_text_from_pdf(
        profile.resume.path
    )


    # Get all jobs from database
    jobs = Job.objects.all()


    # Generate AI recommendations
    recommendations = recommend_database_jobs(
        resume_text,
        jobs
    )


    # Convert score into a value usable by the progress bar
    for item in recommendations:

        item["score_width"] = int(item["score"])


    # Send recommendations to template
    return render(
        request,
        "ai/recommendations.html",
        {
            "recommendations": recommendations
        }
    )
