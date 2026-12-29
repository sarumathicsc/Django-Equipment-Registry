from django.shortcuts import render
#Allows us to create API views for HTTP methods like GET and POST.
from rest_framework.decorators import api_view
#Sends API responses, usually as JSON.
from rest_framework.response import Response
#Retrieves equipment records from the database.
from equipment.models import Equipment
#Converts equipment objects into serialized data.
from .serializers import EquipmentSerializer
#status provides readable HTTP status codes.
#get_object_or_404 retrieves an equipment record by ID or returns a 404 response if it doesn't exist.
from rest_framework import status
from rest_framework.generics import get_object_or_404
#Imports the asynchronous library
import asyncio
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from equipment.models import Equipment
from asgiref.sync import sync_to_async

#allows this API to handle GET requests.
@api_view(['GET','POST'])#decorator
def equipment_list_api(request):
    if request.method == 'GET':
        #retrieves all equipment records from the database.
        equipment = Equipment.objects.all()
        #tells the serializer that we are converting multiple records, not just one.
        serializer = EquipmentSerializer(equipment, many=True)
        #returns the serialized equipment data as an API response.
        return Response(serializer.data)

    #checks whether the client sent a POST request.
    elif request.method == 'POST':
        #retrieves the submitted equipment details.prepares the incoming data for validation.
        serializer = EquipmentSerializer(data=request.data)
        #checks whether the data is valid.
        if serializer.is_valid():
            #creates a new equipment record in SQLite.
            serializer.save()
            #returns HTTP 201 Created when successful.
            return Response(serializer.data, status=201)
            #returns HTTP 400 Bad Request when validation fails.
        return Response(serializer.errors, status=400)

#allows the same API view to handle three HTTP methods
@api_view(['PUT', 'PATCH','DELETE'])
#pk -> receives the equipment ID from the URL
def equipment_detail_api(request, pk):
    #finds the equipment record.
    equipment = get_object_or_404(Equipment, pk=pk)

    if request.method == 'DELETE':
        #emoves the selected equipment record from SQLite.
        equipment.delete()
        #sends a confirmation message.
        return Response(
            {"message": "Equipment deleted successfully"},
            #indicates that the deletion succeeded.
            status=status.HTTP_200_OK
        )

    serializer = EquipmentSerializer(
        equipment,
        #receives the updated information.
        data=request.data,
        #allows PATCH to update selected fields only.
        partial=(request.method == 'PATCH')
    )
    
    if serializer.is_valid():
        #saves the updated record.
        serializer.save()
        #confirms successful updating.
        return Response(serializer.data, status=status.HTTP_200_OK)
    #HTTP_400_BAD_REQUEST – indicates invalid data.
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#Creates an asynchronous Django view.
async def async_test_view(request):
    print("Async view started")
    #Waits asynchronously for three seconds.
    await asyncio.sleep(3)

    print("Async view completed")
    #Sends the response to the browser.
    return HttpResponse("Hello! This is my first Async Django View.")

async def async_equipment_view(request):
    #retrieves the first equipment record asynchronously.await waits for the database result.
    equipment = await Equipment.objects.afirst()
    #If no equipment exists, it returns a message.
    if equipment is None:
        return HttpResponse("No equipment found.")
    #Otherwise, it displays the equipment name.
    return HttpResponse(
        f"Equipment Name: {equipment.equipment_name}"
    )

async def async_equipment_list(request):
    equipment_names = []
    #async for iterates over an asynchronous iterator.
    #Django supports asynchronous iteration over QuerySets.
    async for equipment in Equipment.objects.all():
        equipment_names.append(equipment.equipment_name)

    return HttpResponse(
        "Equipment List: " + ", ".join(equipment_names)
    )

#A normal synchronous function.
def get_equipment_count():
    return Equipment.objects.count()
#Adapts it for asynchronous execution.
async def async_equipment_count(request):
    #Waits for the result.
    count = await sync_to_async(get_equipment_count)()
    #Displays the result.
    return HttpResponse(
        f"Total Equipment Records: {count}"
    )