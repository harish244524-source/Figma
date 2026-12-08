from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import EventRegistration

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        event = request.POST.get('event')

        EventRegistration.objects.create(
            name=name,
            email=email,
            phone=phone,
            event=event
        )

        messages.success(
            request,
            'Registration Successful!'
        )

        return redirect('home')

    return render(request, 'register.html')