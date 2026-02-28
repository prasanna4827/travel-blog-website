from django.shortcuts import render, get_object_or_404
from .models import BlogPost
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import JsonResponse

# Home page                                   
def index(request):
    return render(request, "index.html")

# About page
def about(request):
    return render(request, "about.html")

# Contact page
def contact(request):
    return render(request, "contact.html")


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True)
    return render(request, 'blog.html', {'posts': posts})

def blog_detail(request, id):
    post = get_object_or_404(BlogPost, id=id)
    return render(request, "blog/blog_post.html", {"post": post})


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Check password match
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        # Check existing user
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        # Create user and auto-login
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        # Auto-login the new user
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

        messages.success(request, "Account created successfully. You are now logged in.")
        return redirect('index')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        next_url = request.POST.get('next') or request.GET.get('next')
        remember = request.POST.get('remember')

        # Authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  
           
            if remember:
                request.session.set_expiry(1209600) 
            else:
                request.session.set_expiry(0)  

            messages.success(request, "Logged in successfully")
            if next_url:
                return redirect(next_url)
            return redirect('index')   
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)   # Proper logout
    return redirect('login')


def check_username(request):
   
    username = request.GET.get('username', '').strip()
    available = False
    if username:
        available = not User.objects.filter(username__iexact=username).exists()
    return JsonResponse({'available': available})