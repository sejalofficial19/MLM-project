#!/usr/bin/env python
import os
import sys
import django
from django.core.management import execute_from_command_line

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mlm_project.settings')
    django.setup()
    
    from django.contrib.auth.models import User
    from accounts.models import UserProfile, Commission
    from accounts.views import distribute_commission
    
    print("=== MLM System Test ===")
    
    # Test 1: Create test users
    print("\\n1. Creating test users...")
    
    # Create root user
    if not User.objects.filter(username='root_user').exists():
        root_user = User.objects.create_user('root_user', 'root@test.com', 'pass123')\
        root_profile = UserProfile.objects.create(\n            user=root_user,\n            phone_number='1234567890',\n            tier=5999\n        )\n        print(f"Created root user: {root_profile.referral_code}")\n    else:\n        root_profile = UserProfile.objects.get(user__username='root_user')\n        print(f"Root user exists: {root_profile.referral_code}")\n    \n    # Create level 1 users\n    for i in range(2):\n        username = f'level1_user{i+1}'\n        if not User.objects.filter(username=username).exists():\n            user = User.objects.create_user(username, f'{username}@test.com', 'pass123')\n            profile = UserProfile.objects.create(\n                user=user,\n                phone_number=f'123456789{i}',\n                tier=2999,\n                referrer=root_profile\n            )\n            distribute_commission(profile, profile.tier)\n            print(f"Created {username}: {profile.referral_code}")\n    \n    # Test 2: Verify commission distribution\n    print("\\n2. Testing commission distribution...")\n    root_profile.refresh_from_db()\n    commissions = Commission.objects.filter(to_user=root_profile)\n    total_earned = sum(c.amount for c in commissions)\n    print(f"Root user wallet: ₹{root_profile.wallet_balance}")\n    print(f"Total commissions: ₹{total_earned}")\n    \n    # Test 3: Tree structure\n    print("\\n3. Testing tree structure...")\n    direct_referrals = root_profile.userprofile_set.count()\n    print(f"Direct referrals: {direct_referrals}")\n    \n    # Test 4: Referral code uniqueness\n    print("\\n4. Testing referral code uniqueness...")\n    codes = UserProfile.objects.values_list('referral_code', flat=True)\n    unique_codes = set(codes)\n    print(f"Total codes: {len(codes)}, Unique codes: {len(unique_codes)}")\n    print("Uniqueness test:", "PASSED" if len(codes) == len(unique_codes) else "FAILED")\n    \n    print("\\n=== Test Complete ===")