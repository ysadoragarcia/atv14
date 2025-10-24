from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def agenda(request, data):
    try:
        data_obj = datetime.strptime(data, "%Y-%m-%d")
        return HttpResponse(f"Data válida: {data_obj.date()}")
    except ValueError:
        return HttpResponse("Formato de data inválido. Use YYYY-MM-DD.")


# Create your views here.
