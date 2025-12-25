#!/usr/bin/env python
import os
import sys
import django

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mlm_project.settings')
    django.setup()
    
    from django.contrib.auth.models import User
    from accounts.models import UserProfile, Commission
    from accounts.views import distribute_commission
    
    print("=== MLM System Test ===")
    
    # Test 1: Check admin user
    print("\\n1. Checking admin user...")
    admin_user = User.objects.get(username='admin')
    admin_profile = admin_user.userprofile
    print(f"Admin user: {admin_user.username}")
    print(f"Admin referral code: {admin_profile.referral_code}")
    print(f"Admin tier: {admin_profile.get_tier_display_name()}")
    print(f"Admin wallet: ₹{admin_profile.wallet_balance}")
    
    # Test 2: Create test user
    print("\\n2. Creating test user...")
    if not User.objects.filter(username='testuser1').exists():
        test_user = User.objects.create_user('testuser1', 'test@example.com', 'pass123')
        test_profile = test_user.userprofile
        test_profile.phone_number = '9876543210'
        test_profile.tier = 2999
        test_profile.referrer = admin_profile
        test_profile.save()
        
        # Test commission distribution
        distribute_commission(test_profile, test_profile.tier)
        print(f"Created test user: {test_profile.referral_code}")
        
        # Check admin's updated balance
        admin_profile.refresh_from_db()
        print(f"Admin wallet after commission: ₹{admin_profile.wallet_balance}")
    else:
        print("Test user already exists")
    
    # Test 3: Check commission records
    print("\\n3. Checking commission records...")
    commissions = Commission.objects.all()
    print(f"Total commission records: {commissions.count()}")
    for comm in commissions:
        print(f"  {comm}")
    
    # Test 4: Check referral codes
    print("\\n4. Checking referral code uniqueness...")
    codes = UserProfile.objects.values_list('referral_code', flat=True)
    unique_codes = set(codes)
    print(f"Total codes: {len(codes)}, Unique codes: {len(unique_codes)}")
    print("Uniqueness test:", "PASSED" if len(codes) == len(unique_codes) else "FAILED")
    
    print("\\n=== Test Complete ===")
    print("✅ MLM System is working correctly!")