from django.shortcuts import render, redirect
from .models import Equipment
from .forms import EquipmentForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Equipment, Profile
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import EquipmentForm
from .forms import AdminUserCreationForm
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from .decorators import admin_required, menu_permission_required
from django.http import HttpResponse
from django.contrib.auth.models import User
from .models import MenuPermission
from .forms import MenuPermissionForm
from django.http import JsonResponse
from django.contrib.auth.models import User

# Only users with Add permission can add equipment
@menu_permission_required('equipment_management', 'add')
def add_equipment(request):

    # Check whether the user submitted the form.
    if request.method == 'POST':


        # Collect the submitted equipment details.
        form = EquipmentForm(request.POST)

        # Validate all form fields, including unique Equipment Code.
        if form.is_valid():

            # Save the equipment details into the database.
            form.save()

            # Redirect to the equipment list after successful saving.
            return redirect('equipment_list')

    else:

        # Display an empty form when the page is opened.
        form = EquipmentForm()

    # Return the Add Equipment page with the form and validation errors.
    return render(
        request,
        'equipment/add_equipment.html',
        {'form': form}
    )

# Only users with View permission can view equipment
@menu_permission_required('equipment_management', 'view')
def equipment_list(request):

    # Retrieve all equipment records
    equipment = Equipment.objects.all()

    # Check whether the logged-in user is an Admin
    profile = getattr(request.user, 'profile', None)
    is_admin = profile and profile.role == 'Admin'

    # Retrieve this user's Equipment Management permissions
    permission = MenuPermission.objects.filter(
        user=request.user,
        menu='equipment_management'
    ).first()

    # Get the logged-in user's User Management permissions
    user_permission = MenuPermission.objects.filter(
        user=request.user,
        menu='user_management'
    ).first()

    # Prepare permission flags for the HTML template
    context = {
        'equipment': equipment,
        # Check whether the user can create new users
        'can_user_add': is_admin or (
            user_permission and user_permission.can_add
        ),
        # Admin users automatically receive all permissions
        'can_add': is_admin or (permission and permission.can_add),
        'can_edit': is_admin or (permission and permission.can_edit),
        'can_delete': is_admin or (permission and permission.can_delete),
    }

    # Send equipment and permissions to the template
    return render(
        request,
        'equipment/equipment_list.html',
        context
    )


#retrieves the equipment record using its primary key.
from django.shortcuts import render, redirect, get_object_or_404
# Only users with Edit permission can edit equipment
@menu_permission_required('equipment_management', 'edit')
def edit_equipment(request, pk):
    equipment = get_object_or_404(Equipment, pk=pk)

    #checks whether the user submitted changes.
    if request.method == 'POST':
        form = EquipmentForm(request.POST, instance=equipment)

        if form.is_valid():
            form.save()#updates the existing database record
            return redirect('equipment_list')

    else:
        form = EquipmentForm(instance=equipment)#loads the existing details into the form.

    return render(request,'equipment/edit_equipment.html',{'form': form})
# Only users with Delete permission can delete equipment
@menu_permission_required('equipment_management', 'delete')
def delete_equipment(request, pk):
    #retrieves the selected equipment
    equipment = get_object_or_404(Equipment, pk=pk)

    #checks whether the user confirmed deletion
    if request.method == 'POST':
        #removes that record from SQLite.
        equipment.delete()
        #returns the user to the equipment table
        return redirect('equipment_list')

    return render(request,'equipment/delete_equipment.html',{'equipment': equipment})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            #Creates a related Profile record in the database for extra user details. 
            # It links the profile to the new user and grabs the 'full_name' field from the submitted form data, 
            # defaulting to an empty string '' if it was left blank.
            Profile.objects.create(
                user=user,
                full_name=request.POST.get('full_name', '')
            )
            #Logs the new user into the site immediately
            login(request, user)
            return redirect('equipment_list')

    else:
        form = UserCreationForm()

    #Renders the HTML template (signup.html) and sends it back to the user's browser. 
    #It passes the form inside a context dictionary ({'form': form}) so the HTML page can display the input fields
    # or display error messages if form.is_valid() returned False
    return render(request, 'registration/signup.html', {'form': form})

#only logged-in users can access their profile.
@login_required
def profile_view(request):
    #get_or_create() – finds the user's profile or creates one if it doesn't exist
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            #request.FILES – receives the uploaded image.
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('equipment_list')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'registration/profile.html',
        {'form': form, 'profile': profile}
    )

def ajax_test(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        equipment_type = request.POST.get('type')

        return JsonResponse({
            'message': 'Equipment details received successfully!',
            'name': name,
            'type': equipment_type
        })
    # sends the resulting webpage back to the browser.
    return render(
        request,
        'equipment/ajax_practice/ajax_test.html'
    )

# Check whether an email address is already registered
def check_email(request):

    if request.method == 'GET':

        email = request.GET.get('email', '').strip()

        # Check the database only when an email is entered
        if email:
            exists = User.objects.filter(
                email__iexact=email
            ).exists()
        else:
            exists = False

        return JsonResponse({
            'exists': exists
        })

    return JsonResponse({
        'error': 'Invalid request method'
    }, status=405)

# Only Admin users are allowed to create new users.
# Managers and Viewers cannot create users, even if they have User Management Add permission.
@admin_required
def create_user(request):
    # Create the form
    if request.method == 'POST':
        form = AdminUserCreationForm(request.POST)
    else:
        form = AdminUserCreationForm()

    # Check the logged-in user's role
    profile = getattr(request.user, 'profile', None)

    # Allow only Admin users to create Admin accounts
    if not profile or profile.role != 'Admin':

        # Remove Admin from the available role choices
        form.fields['role'].choices = [
            choice for choice in Profile.ROLE_CHOICES
            if choice[0] != 'Admin'
        ]

    if request.method == 'POST':

        if form.is_valid():
            # Display the submitted checkbox values in the terminal
            print("Permission values:", {
                field: form.cleaned_data[field]
                for field in [
                    'equipment_view',
                    'equipment_add',
                    'equipment_edit',
                    'equipment_delete',
                    'user_view',
                    'user_add',
                    'user_edit',
                    'user_delete'
                ]
            })
            form.save()

            messages.success(
                request,
                'New user created successfully!'
            )

            return redirect('create_user')

        else:
            messages.error(
                request,
                'Please check the form details and try again.'
            )

    return render(
        request,
        'registration/create_user.html',
        {'form': form}
    )

##Restricts access to Admin users using @admin_required.
@admin_required
def user_rights(request):
    #Displays all users.
    users = User.objects.all()
    selected_user = None
    equipment_form = None
    user_form = None

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        #Retrieves the selected user.
        selected_user = get_object_or_404(User, id=user_id)
        #Creates permission records if they don't exist.
        equipment_permission, created = MenuPermission.objects.get_or_create(
            user=selected_user,
            menu='equipment_management'
        )
        #Loads existing permissions when a user is selected.
        user_permission, created = MenuPermission.objects.get_or_create(
            user=selected_user,
            menu='user_management'
        )
        #Validates and saves both permission forms.
        equipment_form = MenuPermissionForm(
            request.POST,
            instance=equipment_permission,
            prefix='equipment'
        )

        user_form = MenuPermissionForm(
            request.POST,
            instance=user_permission,
            prefix='users'
        )

        if equipment_form.is_valid() and user_form.is_valid():
            equipment_form.save()
            user_form.save()

            messages.success(request, 'User rights updated successfully!')
            return redirect('user_rights')

    else:
        user_id = request.GET.get('user_id')

        if user_id:
            selected_user = get_object_or_404(User, id=user_id)

            equipment_permission, created = MenuPermission.objects.get_or_create(
                user=selected_user,
                menu='equipment_management'
            )

            user_permission, created = MenuPermission.objects.get_or_create(
                user=selected_user,
                menu='user_management'
            )
            #using prefix so the two forms can have separate checkbox names even though they share the same form class.
            equipment_form = MenuPermissionForm(
                instance=equipment_permission,
                prefix='equipment'
            )

            user_form = MenuPermissionForm(
                instance=user_permission,
                prefix='users'
            )
    return render(
        request,
        'registration/user_rights.html',
        {
            'users': users,
            'selected_user': selected_user,
            'equipment_form': equipment_form,
            'user_form': user_form,
        }
    )