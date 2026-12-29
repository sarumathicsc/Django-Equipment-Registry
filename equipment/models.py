
from django.db import models
from django.conf import settings

class Equipment(models.Model):
    equipment_name = models.CharField(max_length=100)
    equipment_type = models.CharField(max_length=100)
    equipment_code = models.CharField(max_length=50, unique=True)
    capacity = models.CharField(max_length=50)

    def __str__(self):
        return self.equipment_name

class MenuPermission(models.Model):

    MENU_CHOICES = [
        ('equipment_management', 'Equipment Management'),
        ('user_management', 'User Management'),
    ]
    #Identifies the user receiving permissions.
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='menu_permissions'
    )
    #Identifies the application section.
    menu = models.CharField(
        max_length=50,
        choices=MENU_CHOICES
    )
    #Allows viewing records.
    can_view = models.BooleanField(default=False)
    #- Allows adding records.
    can_add = models.BooleanField(default=False)
    #Allows editing records.
    can_edit = models.BooleanField(default=False)
    #Allows deleting records.
    can_delete = models.BooleanField(default=False)

    class Meta:
        #Prevents duplicate permission records for the same user and menu.
        unique_together = ('user', 'menu')

    def __str__(self):
        return f"{self.user.username} - {self.menu}"
    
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