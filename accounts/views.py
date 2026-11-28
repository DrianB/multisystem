from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        # Look up matching user(s) by email
        users = User.objects.filter(email__iexact=email)
        authenticated_user = None

        for candidate in users:
            check = authenticate(
                request,
                username=candidate.username,
                password=password,
            )
            print("DEBUG candidate:", candidate.username, "password_ok:", candidate.check_password(password), "auth_result:", check)
            if check is not None:
                authenticated_user = check
                break

        if authenticated_user is not None:
            login(request, authenticated_user)
            messages.success(
                request,
                f"Welcome back, {authenticated_user.first_name or authenticated_user.email}! Your guitar journey continues.",
                extra_tags="login_popup",
            )
            return redirect("home")

        messages.error(request, "Invalid email or password.")

    return render(request, "accounts/login.html")


def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, "accounts/register.html")

        if User.objects.filter(username__iexact=email).exists() or User.objects.filter(email__iexact=email).exists():
            messages.error(request, "An account with this email already exists.")
            return render(request, "accounts/register.html")

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        login(request, user)
        messages.success(
            request,
            f"Account created! Welcome to Strumify, {first_name}!",
            extra_tags="register_popup",
        )
        return redirect("home")

    return render(request, "accounts/register.html")


@login_required(login_url="login")
def home_view(request):
    return render(request, "accounts/home.html")


def logout_view(request):
    logout(request)
    return redirect("login")