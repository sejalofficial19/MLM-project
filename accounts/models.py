from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
import string
import random


def generate_referral_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))


class UserProfile(models.Model):
    TIER_CHOICES = [
        (1999, 'Rank 1'),
        (2999, 'Rank 2'),
        (5999, 'Rank 3'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    referral_code = models.CharField(max_length=10, unique=True, default=generate_referral_code)
    referrer = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)
    tier = models.IntegerField(choices=TIER_CHOICES)
    wallet_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.referral_code}"
    
    def get_tier_display_name(self):
        return dict(self.TIER_CHOICES)[self.tier]


class Commission(models.Model):
    from_user = models.ForeignKey(UserProfile, related_name='commissions_given', on_delete=models.CASCADE)
    to_user = models.ForeignKey(UserProfile, related_name='commissions_received', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    level = models.IntegerField()  # 1-5
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Level {self.level}: ${self.amount} from {self.from_user.user.username} to {self.to_user.user.username}"


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(
            user=instance,
            phone_number='',
            tier=1999
        )