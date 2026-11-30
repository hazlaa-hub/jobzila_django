from django.urls import path
from .views import (
    index_view,
    job_listing_view,
    job_search_view,
    contact_view,
    terms_view,
    privacy_view,
)

urlpatterns = [
    path('', index_view, name='home'),
    path('jobs/', job_listing_view, name='job_listing'),
    path('search/', job_search_view, name='job_search'),
    path('contact/', contact_view, name='contact'),
    path('terms/', terms_view, name='terms'),
    path('privacy/', privacy_view, name='privacy'),
]