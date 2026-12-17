
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Equipment, Profile


# Equipment Form
class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = [
            'equipment_name',
            'equipment_type',
            'equipment_code',
            'capacity'
        ]


# Profile Form
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'photo']


# Admin User Creation Form
class AdminUserCreationForm(UserCreationForm):

    # User's full name
    full_name = forms.CharField(
        max_length=100,
        required=True
    )

    # User's email address
    email = forms.EmailField(
        required=True
    )
    #creates a required dropdown menu named role in a Django form, 
    # populated with the options defined in Profile.ROLE_CHOICES
    # User's role
    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES,
        required=True
    )

    #This inner class connects a Django ModelForm to the User database model and 
    # limits the form to only show the username and email fields.
    class Meta:
        model = User
        fields = ('username', 'email')

    # Check whether the email already exists
    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email address is already registered."
            )

        return email

    # Save the new user and create their profile
    def save(self, commit=True):

        user = super().save(commit=False)

        user.email = self.cleaned_data['email']

        if commit:
            user.save()

            Profile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                role=self.cleaned_data['role']
            )

        return user
