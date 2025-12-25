from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from accounts.models import UserProfile, Commission
from django.db.models import Sum

@staff_member_required
def custom_admin_index(request):
    # Get statistics
    total_users = UserProfile.objects.count()
    total_commissions = Commission.objects.count()
    total_earnings = Commission.objects.aggregate(total=Sum('amount'))['total'] or 0
    
    context = {
        'total_users': total_users,
        'total_commissions': total_commissions,
        'total_earnings': total_earnings,
    }
    
    return render(request, 'admin/custom_index.html', context)