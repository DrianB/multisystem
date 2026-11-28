from django.shortcuts import render, redirect, get_object_or_404
from .models import UserProfile


def home(request):
    profile, created = UserProfile.objects.get_or_create(
        id=1,
        defaults={
            'name': 'Doe',
            'bio': 'Welcome to my profile!',
            'location': 'Philippines'
        }
    )

    if request.method == 'POST':
        profile.name = request.POST.get('name')
        profile.bio = request.POST.get('bio')
        profile.location = request.POST.get('location')

        if request.FILES.get('profile_picture'):
            profile.profile_picture = request.FILES['profile_picture']

        if request.FILES.get('cover_photo'):
            profile.cover_photo = request.FILES['cover_photo']

        profile.save()
        return redirect('home')

    return render(request, 'profile/home.html', {
        'profile': profile
    })