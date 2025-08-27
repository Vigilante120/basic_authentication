from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import *
from django.contrib.auth import views as auth_views

# Create your views here.
def index(request):
    return render(request, "accounts/index.html")

def signup_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords don't match")
        
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email Already Exists")

        else:
            user = User.objects.create_user(username=email, email=email, password=password1)
            user.save()
            messages.success(request, "Signup Successful. Redirecting to login page.")
            return redirect('login')
    
    return render(request, "accounts/signup.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username') # username is email chill
        password = request.POST.get('password')
        # email dekhlu exist krta hai ki nahi
        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid Email')
            return redirect('login')
        # authentication user credentials
        user = authenticate(username=username, password=password)
        if user is None:
            messages.error(request, "Invalid Password")
            return redirect('login')
        else:
            login(request, user)
            return redirect('profile') # never use hardcoded /url path/ keet it dynamic babygirl
        
    return render(request, "accounts/login.html")

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html', {'email': request.user.email})

