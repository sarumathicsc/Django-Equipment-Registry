from django.urls import path
from . import views

urlpatterns = [
    #- path() defines the URL.
    #'equipment/' is the endpoint path.
    #views.equipment_list_api connects the URL to your GET API view.
    #name gives the URL a reusable name.
    path('equipment/', views.equipment_list_api, name='equipment_list_api'),
    path(
        #<int:pk> captures the equipment ID from the URL.
        'equipment/<int:pk>/',
        views.equipment_detail_api,
        name='equipment_detail_api'
    ),
    path('async-test/', views.async_test_view, name='async_test_view'),
    path(
    'async-equipment/',
    views.async_equipment_view,
    name='async_equipment_view'
    ),
    path(
        'async-equipment-list/',
        views.async_equipment_list,
        name='async_equipment_list'
    ),
    path(
    'async-equipment-count/',
    views.async_equipment_count,
    name='async_equipment_count'
    ),
]