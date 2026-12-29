#API communication
from django.http import JsonResponse

def equipment_data(request):
    data = {
        "name": "Laptop",
        "type": "Electronics",
        "price": 50000
    }

    return JsonResponse(data)