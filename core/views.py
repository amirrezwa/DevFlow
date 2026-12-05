from django.http import JsonResponse
from django.shortcuts import render

def health_check(request):
    return JsonResponse({
        "status": "success",
        "message": "DevFlow API is running",
        "version": "1.0.0"
    })

def home(request):
    context = {
        "title": "DevFlow",
        "description": "Your project management platform",
    }

    return render(
        request,
        "core/home.html",
        context
    )
