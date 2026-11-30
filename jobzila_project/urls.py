from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('jobs.urls')),          # This pulls in all our jobs app URLs!
    path('blog/', include('blog.urls')),     # <--- Your new blog app URLs!
]