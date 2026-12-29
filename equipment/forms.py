
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Equipment, Profile, MenuPermission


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
    # Equipment Management permissions
    equipment_view = forms.BooleanField(required=False)
    equipment_add = forms.BooleanField(required=False)
    equipment_edit = forms.BooleanField(required=False)
    equipment_delete = forms.BooleanField(required=False)

    # User Management permissions
    user_view = forms.BooleanField(required=False)
    user_add = forms.BooleanField(required=False)
    user_edit = forms.BooleanField(required=False)
    user_delete = forms.BooleanField(required=False)

    #This inner class connects a Django ModelForm to the User database model and 
    # limits the form to only show the username and email fields.
    class Meta:
        model = User
        fields = (
                    'username',
                    'email',
                    'full_name',
                    'role',
                    'equipment_view',
                    'equipment_add',
                    'equipment_edit',
                    'equipment_delete',
                    'user_view',
                    'user_add',
                    'user_edit',
                    'user_delete',
                )

    # Check whether the email already exists
    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email address is already registered."
            )

        return email
    # Save the new user, create their profile, and assign menu permissions
    def save(self, commit=True):

        # Create the user object without saving immediately
        user = super().save(commit=False)

        # Assign the email address
        user.email = self.cleaned_data['email']

        if commit:
            # Save the user
            user.save()

            # Create the user's profile
            Profile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                role=self.cleaned_data['role']
            )

            # Save Equipment Management permissions
            MenuPermission.objects.create(
                user=user,
                menu='equipment_management',
                can_view=self.cleaned_data['equipment_view'],
                can_add=self.cleaned_data['equipment_add'],
                can_edit=self.cleaned_data['equipment_edit'],
                can_delete=self.cleaned_data['equipment_delete']
            )

            # Save User Management permissions
            MenuPermission.objects.create(
                user=user,
                menu='user_management',
                can_view=self.cleaned_data['user_view'],
                can_add=self.cleaned_data['user_add'],
                can_edit=self.cleaned_data['user_edit'],
                can_delete=self.cleaned_data['user_delete']
            )

        return user
    
#This form connects our permission model to Django's form system.
class MenuPermissionForm(forms.ModelForm):
    #It will provide four checkboxes:View, Add, Edit, Delete
    #We exclude user and menu because those will be selected and handled by our Django view.
    class Meta:
        model = MenuPermission
        fields = [
            'can_view',
            'can_add',
            'can_edit',
            'can_delete'
        ]

        widgets = {
            'can_view': forms.CheckboxInput(),
            'can_add': forms.CheckboxInput(),
            'can_edit': forms.CheckboxInput(),
            'can_delete': forms.CheckboxInput(),
        }