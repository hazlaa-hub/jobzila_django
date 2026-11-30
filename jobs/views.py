from django.shortcuts import render
from .models import Job

def index_view(request):
    return render(request, 'jobs/index.html')

def job_listing_view(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_listing.html', {'jobs': jobs})

def job_search_view(request):
    return render(request, 'jobs/job_search.html')

def contact_view(request):
    return render(request, 'jobs/contact_us.html')

def terms_view(request):
    return render(request, 'jobs/terms.html')

def privacy_view(request):
    return render(request, 'jobs/privacy.html')