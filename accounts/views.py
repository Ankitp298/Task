from django.shortcuts import render,redirect
from accounts.forms import RegisterForm,LoginForm,ProfileForm
from django.contrib.auth import login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Profile
from blog.models import Blog

# Create your views here.
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful!")
            return redirect('login')
        return render(request,'accounts/register.html',{"form":form})
    else:
        form = RegisterForm()
    return render(request,'accounts/register.html',{"form":form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Login successful!")
            return redirect('dashboard')
        return render(request,'accounts/login.html',{"form":form})
    else:
        form = LoginForm()
    return render(request,'accounts/login.html',{"form":form})

def logout_view(request):
    logout(request)
    messages.success(request,"Logout Successfully!!")
    return redirect('login')

@login_required
def dashboard(request):
    profile = Profile.objects.get(user=request.user)  
    user_blogs = Blog.objects.filter(author=request.user) 

    context = {
        "profile": profile,
        "blogs": user_blogs, 
    }
    return render(request, "accounts/dashboard.html", context)


@login_required
def profile_view(request):
    user = request.user
    profile = user.profile  
    # user_blogs = user.blogs.all()  

    context = {
        "profile": profile,
        # "blogs": user_blogs
    }
    return render(request, "accounts/profile.html", context)

@login_required
def update_profile(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "accounts/update_profile.html", {"form": form})

@login_required
def delete_profile(request):
    user = request.user
    if request.method == "POST":
        logout(request)  
        user.delete()  
        return redirect("home")
    return render(request, "accounts/delete_profile.html")


