import os

import dotenv
from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import CustomUserManager

dotenv.load_dotenv()
DEFAULT_AVATAR = os.getenv("DEFAULT_AVATAR")


class CustomUser(AbstractUser):
    ACCOUNT_TYPES = (
        ('HIRING', 'Hiring'),
        ('EMPLOYABLE', 'Employable'),
    )
    username = None
    email = models.EmailField(unique=True, null=False, blank=False)
    new_email = models.EmailField(blank=True, null=True)
    is_dev = models.BooleanField(default=False)
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES, default='EMPLOYABLE')
    avatar = models.CharField(max_length=1000, default=DEFAULT_AVATAR)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name", "is_dev", "account_type"]

    objects = CustomUserManager()

    def __str__(self):
        return f"User profile of {self.email}"


class Swipe(models.Model):
    swiper = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='swipes_made')
    swiped_on = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='swipes_received')
    is_like = models.BooleanField()  # True for Right (Like), False for Left (Pass)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('swiper', 'swiped_on')
