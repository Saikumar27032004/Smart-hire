from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

from .forms import RegisterForm, ProfileForm
from .models import Profile

from jobs.models import Job
from applications.models import Application


# Register
def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            Profile.objects.create(
                user=user,
                role=form.cleaned_data['role']
            )

            messages.success(
                request,
                "Registration successful!"
            )

            return redirect('login')

    else:

        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# Login
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(
        request,
        'accounts/login.html'
    )


# Logout
def user_logout(request):

    logout(request)

    return redirect('home')


# Dashboard
@login_required
def dashboard(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    # Recruiter Dashboard
    if profile.role == 'recruiter':

        total_jobs = Job.objects.filter(
            recruiter=request.user
        ).count()

        total_applications = Application.objects.filter(
            job__recruiter=request.user
        ).count()

        shortlisted = Application.objects.filter(
            job__recruiter=request.user,
            status='shortlisted'
        ).count()

        selected = Application.objects.filter(
            job__recruiter=request.user,
            status='selected'
        ).count()

        context = {
            'total_jobs': total_jobs,
            'total_applications': total_applications,
            'shortlisted': shortlisted,
            'selected': selected,
        }

        return render(
            request,
            'accounts/recruiter_dashboard.html',
            context
        )

    # Job Seeker Dashboard
    else:

        total_applications = Application.objects.filter(
            applicant=request.user
        ).count()

        shortlisted = Application.objects.filter(
            applicant=request.user,
            status='shortlisted'
        ).count()

        selected = Application.objects.filter(
            applicant=request.user,
            status='selected'
        ).count()

        context = {
            'total_applications': total_applications,
            'shortlisted': shortlisted,
            'selected': selected,
        }

        return render(
            request,
            'accounts/jobseeker_dashboard.html',
            context
        )


# My Applications
@login_required
def my_applications(request):

    applications = Application.objects.filter(
        applicant=request.user
    ).select_related(
        'job'
    ).order_by(
        '-applied_at'
    )

    return render(
        request,
        'accounts/my_applications.html',
        {'applications': applications}
    )


# Recruiter Applications
@login_required
def recruiter_applications(request):

    applications = Application.objects.filter(
        job__recruiter=request.user
    ).select_related(
        'job',
        'applicant'
    ).order_by(
        '-applied_at'
    )

    return render(
        request,
        'accounts/recruiter_applications.html',
        {'applications': applications}
    )


# Profile
@login_required
def profile(request):

    user_profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=user_profile,
            role=user_profile.role
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile updated successfully!"
            )

            return redirect('profile')

    else:

        form = ProfileForm(
            instance=user_profile,
            role=user_profile.role
        )

    return render(
        request,
        'accounts/profile.html',
        {'form': form}
    )