from django.db import models
from django.db import models
from django.contrib.auth.models import User # Use this import for the default User model
from django.db import models
from django.contrib.auth import get_user_model

# or use get_user_model() for custom user models

class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True, # Makes the user field the primary key of the profile
        related_name='profile'
    )
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username}'s profile"


# Get the custom User model if one is defined, otherwise use the default User
# User = get_user_model()

class Books(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    borrowed = models.BooleanField(default=False)
    author = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='blog_posts' # Optional: defines the reverse relationship name
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
