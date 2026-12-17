
from django.db import models
from django.conf import settings

class Equipment(models.Model):
    equipment_name = models.CharField(max_length=100)
    equipment_type = models.CharField(max_length=100)
    equipment_code = models.CharField(max_length=50, unique=True)
    capacity = models.CharField(max_length=50)

    def __str__(self):
        return self.equipment_name


class Profile(models.Model):

    # Available user roles
    ROLE_CHOICES = [
        ('Admin', 'Admin'),
        ('Manager', 'Manager'),
        ('Viewer', 'Viewer'),
    ]

    # Every user gets one profile
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    # Profile photo
    photo = models.ImageField(
        upload_to='profile_photos/',
        blank=True,
        null=True
    )

    # User's full name
    full_name = models.CharField(max_length=100, blank=True)

    # User's role
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='Viewer'
    )

    def __str__(self):
        return self.user.username

    #Creates a new column named full_name in your Profile database table. Defines the column as a "Character Field. Sets a strict limit of 100 characters.Makes the field optional in forms.
    full_name = models.CharField(max_length=100, blank=True)


#Django's ImageField requires a Python library called Pillow to process uploaded images.