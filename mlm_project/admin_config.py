from django.contrib import admin
from django.conf import settings

# Customize admin site
admin.site.site_header = getattr(settings, 'ADMIN_SITE_HEADER', 'MLM Network Admin')
admin.site.site_title = getattr(settings, 'ADMIN_SITE_TITLE', 'MLM Admin Portal')
admin.site.index_title = getattr(settings, 'ADMIN_INDEX_TITLE', 'Welcome to MLM Network Administration')