from django.db import models


class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True
    )

    cover_photo = models.ImageField(
        upload_to='cover_photos/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name