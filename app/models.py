from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid


class AnonUser(AbstractUser):
    anon_code = models.CharField(
        max_length=36,
        default=uuid.uuid4,
        unique=True
    )


class AnonymousPost(models.Model):
    author = models.ForeignKey(
        AnonUser,
        on_delete=models.CASCADE
    )
    content = models.TextField()
    image = models.ImageField(
        upload_to='posts/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_hidden = models.BooleanField(default=False)


class FriendRelation(models.Model):
    user_from = models.ForeignKey(
        AnonUser,
        related_name='rel_from',
        on_delete=models.CASCADE
    )
    user_to = models.ForeignKey(
        AnonUser,
        related_name='rel_to',
        on_delete=models.CASCADE
    )
    is_accepted = models.BooleanField(default=False)


class UserLocation(models.Model):
    user = models.ForeignKey(
        AnonUser,
        on_delete=models.CASCADE
    )
    latitude = models.FloatField()
    longitude = models.FloatField()
    updated_at = models.DateTimeField(auto_now=True)