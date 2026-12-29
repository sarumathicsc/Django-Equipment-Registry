from functools import wraps
#Returns HTTP 403 Forbidden
from django.core.exceptions import PermissionDenied
#Requires the user to log in
from django.contrib.auth.decorators import login_required

#Our custom decorator
def admin_required(view_func):
    #redirects users who aren't logged in to the login page.
    @login_required
    #preserves the original view's name and metadata.
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):#Supports additional view arguments
        #safely checks whether the user has a Profile.
        profile = getattr(request.user, 'profile', None)

        if profile is None or profile.role != 'Admin':
            #blocks users who aren't Admins with a 403 response.
            raise PermissionDenied
        #Executes the original view
        return view_func(request, *args, **kwargs)

    return wrapper

# Import the permission model
from .models import MenuPermission


# Check whether the logged-in user has permission for a particular action
def menu_permission_required(menu, action):

    def decorator(view_func):

        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            # Allow Admin users to access all menu actions
            profile = getattr(request.user, 'profile', None)

            if profile and profile.role == 'Admin':
                return view_func(request, *args, **kwargs)

            # Find the logged-in user's permission for this menu
            permission = MenuPermission.objects.filter(
                user=request.user,
                menu=menu
            ).first()

            # Check whether the requested action is allowed
            if permission and getattr(permission, f'can_{action}', False):
                return view_func(request, *args, **kwargs)

            # Block access when permission is missing or denied
            raise PermissionDenied

        return wrapper

    return decorator