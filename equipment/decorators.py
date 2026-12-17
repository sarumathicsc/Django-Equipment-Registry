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