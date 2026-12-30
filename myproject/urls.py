from django.contrib import admin
from django.urls import path
from equipment import views
from student import views as student_views
from equipment import views as equipment_views
from django.contrib.auth import views as auth_views

from django.conf import settings
from django.conf.urls.static import static

from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Student app URLs
    path('', student_views.home, name='home'),
    path('register/', student_views.register_student, name='register'),

    # Equipment app URLs
    path('equipment/add/', equipment_views.add_equipment, name='add_equipment'),
    path('equipment/list/', equipment_views.equipment_list, name='equipment_list'),
    path('equipment/edit/<int:pk>/', equipment_views.edit_equipment,name='edit_equipment'),
    path('equipment/delete/<int:pk>/',equipment_views.delete_equipment,name='delete_equipment'),
    path('login/',auth_views.LoginView.as_view( template_name='registration/login.html'),name='login'),

    path('signup/',equipment_views.signup,name='signup'),

    path('logout/',auth_views.LogoutView.as_view(next_page='login'),name='logout'),

    #When the user visits:http://127.0.0.1:8000/profile/
    #Django calls profile_view() from equipment/views.py.
    #Don't remove your existing login, signup, logout or equipment URLs.
    path('profile/', equipment_views.profile_view, name='profile'),
    
    # Admin-only User Creation page
    path('users/create/',equipment_views.create_user,name='create_user'),
    path('ajax-test/',equipment_views.ajax_test,name='ajax_test'),
    # AJAX email validation for Create User form
    path('check-email/',equipment_views.check_email,name='check_email'),
    #It connects the main project URL configuration to the URL configuration inside api_practice.
    path('api/', include('api_practice.urls')),
    #When an Admin opens:http://127.0.0.1:8000/users/rights/   ,Django will call the user_rights view.
    path('users/rights/',views.user_rights, name='user_rights'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
    #allows Django to serve uploaded images during development.
    #identifies the URL for uploaded files.identifies their storage folder.

    