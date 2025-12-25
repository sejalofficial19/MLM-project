from accounts.models import UserProfile, Commission
from django.db.models import Sum

def admin_stats(request):
    if request.path.startswith('/admin/'):
        total_users = UserProfile.objects.count()
        total_commissions = Commission.objects.count()
        total_earnings = Commission.objects.aggregate(total=Sum('amount'))['total'] or 0
        
        return {
            'total_users': total_users,
            'total_commissions': total_commissions,
            'total_earnings': total_earnings,
        }
    return {}