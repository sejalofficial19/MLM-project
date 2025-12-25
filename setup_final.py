#!/usr/bin/env python
import os
import sys
import django

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mlm_project.settings')
    django.setup()
    
    from django.core.management import execute_from_command_line
    from django.contrib.auth.models import User
    from accounts.models import UserProfile
    
    print("Running migrations...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Creating superuser...")
    if not User.objects.filter(username='admin').exists():
        admin_user = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        # Update the auto-created profile
        profile = admin_user.userprofile
        profile.phone_number = '1234567890'
        profile.tier = 5999
        profile.save()
        print("Superuser created: admin/admin123")
    else:
        print("Superuser already exists")
    
    print("\\n=== MLM System Ready! ===")
    print("Run: python manage.py runserver")
    print("Visit: http://127.0.0.1:8000/")
    print("Admin: http://127.0.0.1:8000/admin/ (admin/admin123)")