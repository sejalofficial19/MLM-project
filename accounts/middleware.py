from django.http import HttpResponseRedirect
from django.contrib import messages
from django.urls import reverse
from accounts.models import UserProfile


class UserProfileMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Ensure authenticated users have profiles
        if request.user.is_authenticated:
            try:
                request.user.userprofile
            except UserProfile.DoesNotExist:
                # Create missing profile
                UserProfile.objects.create(
                    user=request.user,
                    phone_number='',
                    tier=1999
                )
        
        response = self.get_response(request)
        return response