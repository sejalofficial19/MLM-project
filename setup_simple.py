#!/usr/bin/env python
import os
import sys
import django

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mlm_project.settings')
    django.setup()
    
    from django.core.management import execute_from_command_line
    from django.contrib.auth.models import User
    
    print("Running migrations...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Creating superuser...")
    if not User.objects.filter(username='admin').exists():
        # Create user without triggering signal
        admin_user = User(username='admin', email='admin@example.com', is_staff=True, is_superuser=True)
        admin_user.set_password('admin123')
        admin_user.save()
        
        # Create profile manually
        from accounts.models import UserProfile
        UserProfile.objects.create(
            user=admin_user,
            phone_number='1234567890',
            tier=5999
        )
        print("Superuser created: admin/admin123")
    else:
        print("Superuser already exists")
    
    print("Setup complete!")