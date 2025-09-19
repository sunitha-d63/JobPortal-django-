from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .models import User, Job, Applicant
from .forms import RegisterForm, JobForm, ApplicantForm

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('job_list')
    else:
        form = RegisterForm()
    return render(request, 'jobportal/register.html', {'form': form})

def job_list(request):
    jobs = Job.objects.filter(is_active=True).order_by('-posted_at')
    return render(request, 'jobportal/job_list.html', {'jobs': jobs})

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'jobportal/job_detail.html', {'job': job})

@login_required
def post_job(request):
    if request.user.role != 'employer':
        messages.error(request, "Only employers can post jobs.")
        return redirect('job_list')

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            messages.success(request, "Job posted successfully!")
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'jobportal/job_post.html', {'form': form})

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.user.role != 'job_seeker':
        messages.error(request, "Only job seekers can apply.")
        return redirect('job_list')

    if request.method == 'POST':
        form = ApplicantForm(request.POST, request.FILES)
        if form.is_valid():
            applicant = form.save(commit=False)
            applicant.user = request.user
            applicant.job = job
            applicant.save()
            messages.success(request, "Applied successfully!")
            return redirect('job_detail', job_id=job.id)
    else:
        form = ApplicantForm()
    return render(request, 'jobportal/apply_job.html', {'form': form, 'job': job})

@login_required
def applicant_list(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.user != job.employer:
        messages.error(request, "You cannot view applicants for this job.")
        return redirect('job_list')
    applicants = job.applicants.all()
    return render(request, 'jobportal/applicant_list.html', {'job': job, 'applicants': applicants})

@login_required
def shortlist_applicant(request, applicant_id):
    applicant = get_object_or_404(Applicant, id=applicant_id)
    if request.user != applicant.job.employer:
        messages.error(request, "Not allowed.")
        return redirect('job_list')
    applicant.shortlisted = True
    applicant.save()
    messages.success(request, f"{applicant.user.username} has been shortlisted.")
    return redirect('applicant_list', job_id=applicant.job.id)

@login_required
def seeker_dashboard(request):
    user = request.user
    applications = Applicant.objects.filter(user=user).select_related('job')
    return render(request, 'jobportal/seeker_dashboard.html', {'applications': applications})
