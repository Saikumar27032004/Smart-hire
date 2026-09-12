from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from jobs.models import Job
from .models import Application


@login_required
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    # Check if user already applied
    already_applied = Application.objects.filter(
        job=job,
        applicant=request.user
    ).exists()

    if already_applied:
        messages.warning(
            request,
            "You have already applied for this job."
        )
        return redirect('job_detail', job_id=job.id)

    if request.method == 'POST':

        resume = request.FILES.get('resume')
        cover_letter = request.POST.get('cover_letter')

        Application.objects.create(
            job=job,
            applicant=request.user,
            resume=resume,
            cover_letter=cover_letter
        )

        messages.success(
            request,
            "Application submitted successfully!"
        )

        return redirect(
            'job_detail',
            job_id=job.id
        )

    return render(
        request,
        'applications/apply.html',
        {'job': job}
    )
def job_detail(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id
    )

    return render(
        request,
        'jobs/job_detail.html',
        {'job': job}
    )
@login_required
def update_status(request, application_id):

    application = get_object_or_404(
        Application,
        id=application_id
    )

    # Only the recruiter who posted the job
    # can update the application
    if application.job.recruiter != request.user:
        return redirect('job_list')

    if request.method == 'POST':

        status = request.POST.get('status')

        if status in [
            'applied',
            'shortlisted',
            'rejected',
            'selected'
        ]:

            application.status = status
            application.save()

        return redirect(
            'recruiter_applications'
        )

    return render(
        request,
        'applications/update_status.html',
        {'application': application}
    )