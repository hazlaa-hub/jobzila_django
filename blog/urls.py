from django.urls import path
from .views import blog_list_view, post_create_view, post_detail_view

urlpatterns = [
    path('', blog_list_view, name='blog_list'),
    path('new/', post_create_view, name='post_create'),
    path('<slug:slug>/', post_detail_view, name='post_detail'),
]