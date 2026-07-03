from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    GENDER_CHOICES = [

    ("Male", "Male"),

    ("Female", "Female"),

    ("Other", "Other"),

    ]

    gender = models.CharField(

        max_length=10,

        choices=GENDER_CHOICES,

        default="Other",

    )

    profile_picture = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    address = models.TextField(
        blank=True
    )

    city = models.CharField(
        max_length=100,
        blank=True
    )

    state = models.CharField(
        max_length=100,
        blank=True
    )

    pincode = models.CharField(
        max_length=10,
        blank=True
    )

    def __str__(self):
        return self.user.username