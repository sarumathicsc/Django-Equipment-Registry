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
from .decorators import admin_required
from django.http import HttpResponse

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

        # Check whether the Equipment Code has a validation error.
        if 'equipment_code' in form.errors:

            # Display a popup message for duplicate Equipment Code.
            messages.error(
                request,
                'This Equipment Code already exists. Please enter a different code.'
            )

    else:

        # Display an empty form when the page is opened.
        form = EquipmentForm()

    # Return the Add Equipment page with the form and validation errors.
    return render(
        request,
        'equipment/add_equipment.html',
        {'form': form}
    )


def equipment_list(request):
    # Django ORM query. It retrieves all equipment records from the SQLite database.
    equipment = Equipment.objects.all()

    #This sends the retrieved records to the HTML template.
    return render(
        request,
        'equipment/equipment_list.html',
        {'equipment': equipment}
    )

#retrieves the equipment record using its primary key.
from django.shortcuts import render, redirect, get_object_or_404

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

# Only Admin users can create new users.
@login_required
def create_user(request):

    # Get the logged-in user's profile.
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    # Check whether the logged-in user is an Admin.
    if profile.role != 'Admin':
        raise PermissionDenied

    # Check whether the form was submitted.
    if request.method == 'POST':

        # Collect the submitted user details.
        form = AdminUserCreationForm(request.POST)

        # Validate username, email and passwords.
        if form.is_valid():

            # Save the new user and create their profile.
            form.save()

            # Display a success popup message.
            messages.success(
                request,
                'New user created successfully!'
            )

            # Return to the user creation page.
            return redirect('create_user')

        else:
            # Display an error popup message.
            messages.error(
                request,
                'Please check the form details and try again.'
            )

    else:
        # Display an empty form.
        form = AdminUserCreationForm()

    # Display the user creation page.
    return render(
        request,
        'registration/create_user.html',
        {'form': form}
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

@admin_required
def create_user(request):
    if request.method == 'POST':
        form = AdminUserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'New user created successfully!')
            return redirect('create_user')

        else:
            messages.error(
                request,
                'Please check the form details and try again.'
            )

    else:
        form = AdminUserCreationForm()

    return render(
        request,
        'registration/create_user.html',
        {'form': form}
    )