from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

def home_view(request):
    """Home page - shows login button if not authenticated"""
    return render(request, 'home.html')

@login_required
def profile_view(request):
    """Profile page - only accessible when logged in"""
    return render(request, 'profile.html', {'user': request.user})

@login_required
def user_data_api(request):
    """Return user data as JSON"""
    user = request.user
    social_account = user.socialaccount_set.filter(provider='google').first()
    
    data = {
        'id': user.id,
        'email': user.email,
        'name': user.get_full_name() or user.username,
        'avatar': social_account.get_avatar_url() if social_account else None,
        'provider': 'google' if social_account else 'email',
    }
    return JsonResponse(data)