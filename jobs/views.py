from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from accounts.models import Profile
from django.core.paginator import Paginator

from .forms import JobForm
from .models import Job


@login_required
def create_job(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if profile.role != 'recruiter':
        return redirect('dashboard')

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(commit=False)

            job.recruiter = request.user

            job.save()

            return redirect('job_list')

    else:

        form = JobForm()

    return render(
        request,
        'jobs/create_job.html',
        {'form': form}
    )

def job_list(request):

    jobs = Job.objects.all().order_by('-created_at')

    return render(
        request,
        'jobs/job_list.html',
        {'jobs': jobs}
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
def job_list(request):

    jobs = Job.objects.all().order_by('-created_at')

    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    job_type = request.GET.get('job_type', '')

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(skills__icontains=query) |
            Q(company__icontains=query)
        )

    if location:
        jobs = jobs.filter(
            location__icontains=location
        )

    if job_type:
        jobs = jobs.filter(
            job_type=job_type
        )

    # Pagination
    paginator = Paginator(jobs, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'jobs': page_obj,
        'page_obj': page_obj,
        'query': query,
        'location': location,
        'job_type': job_type,
    }

    return render(
        request,
        'jobs/job_list.html',
        context
    )
@login_required
def my_jobs(request):

    jobs = Job.objects.filter(
        recruiter=request.user
    ).order_by('-created_at')

    return render(
        request,
        'jobs/my_jobs.html',
        {'jobs': jobs}
    )
@login_required
def edit_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id
    )

    # Only the recruiter who created the job can edit it
    if job.recruiter != request.user:
        return redirect('my_jobs')

    if request.method == 'POST':

        form = JobForm(
            request.POST,
            instance=job
        )

        if form.is_valid():

            form.save()

            return redirect('my_jobs')

    else:

        form = JobForm(
            instance=job
        )

    return render(
        request,
        'jobs/edit_job.html',
        {'form': form, 'job': job}
    )


@login_required
def delete_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id
    )

    # Only the recruiter who created the job can delete it
    if job.recruiter != request.user:
        return redirect('my_jobs')

    if request.method == 'POST':

        job.delete()

        return redirect('my_jobs')

    return render(
        request,
        'jobs/delete_job.html',
        {'job': job}
    )