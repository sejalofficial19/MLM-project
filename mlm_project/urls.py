"""mlm_project URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from . import admin_config  # Import admin customization
from accounts.admin_views import custom_admin_index

# Override admin index
admin.site.index_template = 'admin/custom_index.html'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
]