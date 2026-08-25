from django.shortcuts import render
from django.http import JsonResponse

def welcome(request):
    return JsonResponse({"message": "Welcome"})