from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction, models
from .forms import UserRegistrationForm
from .models import UserProfile, Commission


from decimal import Decimal

COMMISSION_RATES = {
    1: Decimal('0.25'),  # 25%
    2: Decimal('0.18'),  # 18%
    3: Decimal('0.12'),  # 12%
    4: Decimal('0.07'),  # 7%
    5: Decimal('0.03')   # 3%
}


def distribute_commission(new_user_profile, registration_amount):
    current_user = new_user_profile.referrer
    level = 1
    
    while current_user and level <= 5:
        commission_amount = Decimal(str(registration_amount)) * COMMISSION_RATES[level]
        current_user.wallet_balance += commission_amount
        current_user.save()
        
        Commission.objects.create(
            from_user=new_user_profile,
            to_user=current_user,
            amount=commission_amount,
            level=level
        )
        
        level += 1
        current_user = current_user.referrer


def dashboard(request):
    if request.user.is_authenticated:
        try:
            profile = request.user.userprofile
            return render(request, 'dashboard.html', {'profile': profile})
        except UserProfile.DoesNotExist:
            pass
    return render(request, 'dashboard.html')


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                user = form.save()
                
                # Get or create user profile
                profile, created = UserProfile.objects.get_or_create(
                    user=user,
                    defaults={
                        'phone_number': form.cleaned_data['phone_number'],
                        'tier': form.cleaned_data['tier']
                    }
                )
                
                # Set referrer if referral code provided
                referral_code = form.cleaned_data.get('referral_code')
                if referral_code:
                    try:
                        referrer = UserProfile.objects.get(referral_code=referral_code)
                        profile.referrer = referrer
                        profile.save()
                    except UserProfile.DoesNotExist:
                        pass
                
                # Distribute commission
                registration_amount = profile.tier
                distribute_commission(profile, registration_amount)
                
                login(request, user)
                messages.success(request, 'Registration successful!')
                return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    
    return render(request, 'registration/login.html')


def logout_view(request):
    logout(request)
    return redirect('dashboard')


def get_downline_tree(user_profile, max_depth=5, current_depth=0):
    if current_depth >= max_depth:
        return []
    
    direct_referrals = UserProfile.objects.filter(referrer=user_profile).select_related('user')
    tree = []
    
    for referral in direct_referrals:
        tree.append({
            'user': referral,
            'children': get_downline_tree(referral, max_depth, current_depth + 1),
            'level': current_depth + 1
        })
    
    return tree


@login_required
def downline_tree(request, user_id=None):
    if user_id:
        try:
            profile = UserProfile.objects.get(id=user_id)
            # Check if current user can view this tree (must be upline)
            current_profile = request.user.userprofile
            if not is_upline(current_profile, profile):
                messages.error(request, 'Access denied')
                return redirect('downline_tree')
        except UserProfile.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('downline_tree')
    else:
        profile = request.user.userprofile
    
    tree_data = get_downline_tree(profile)
    stats = {
        'total_referrals': count_total_referrals(profile),
        'direct_referrals': profile.userprofile_set.count(),
        'total_commissions': profile.commissions_received.aggregate(total=models.Sum('amount'))['total'] or 0
    }
    
    return render(request, 'downline_tree.html', {
        'profile': profile,
        'tree_data': tree_data,
        'stats': stats
    })


def is_upline(upline_profile, downline_profile):
    current = downline_profile.referrer
    while current:
        if current == upline_profile:
            return True
        current = current.referrer
    return False


def count_total_referrals(profile):
    count = 0
    direct_referrals = profile.userprofile_set.all()
    count += direct_referrals.count()
    
    for referral in direct_referrals:
        count += count_total_referrals(referral)
    
    return count