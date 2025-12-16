from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# ===============================
# SIGNUP
# ===============================
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        password2 = request.POST.get("password2", "")

        if not username or not password:
            messages.error(request, "Username and password are required")
            return render(request, "accounts/signup.html")

        if password != password2:
            messages.error(request, "Passwords do not match")
            return render(request, "accounts/signup.html")

        if len(password) < 6:
            messages.error(request, "Password must be at least 6 characters")
            return render(request, "accounts/signup.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, "accounts/signup.html")

        if email and User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return render(request, "signup.html")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")

    return render(request, "signup.html")


# ===============================
# LOGIN
# ===============================
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            messages.error(request, "Please enter username and password")
            return render(request, "accounts/login.html")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)   # ✅ Django login
            messages.success(request, f"Welcome, {user.username}")
            return redirect("weather_search")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# ===============================
# LOGOUT
# ===============================
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect("login")