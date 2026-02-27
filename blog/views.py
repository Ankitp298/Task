from django.shortcuts import render,redirect,get_object_or_404
from blog.models import Blog
from blog.forms import BlogForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


# Create your views here.
def home(request):
    blogs = Blog.objects.all()
    return render(request,'blog/home.html',{"blogs":blogs})

@login_required
def create_blog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            return redirect('home')
        return render(request,'blog/createblog.html',{"form":form})
    form = BlogForm()
    return render(request,'blog/createblog.html',{"form":form})

def view_blog(request,id):
    blog = Blog.objects.filter(id=id).first()
    return render(request,'blog/viewblog.html',{"v_blog":blog})

# def update_blog(request,id):
#     blogs = get_object_or_404(Blog,id=id)
#     if request.method == "POST":
#         form= BlogForm(request.POST,instance=blogs)
#         if form.is_valid():
#             blog = form.save(commit=False)
#             blog.author = request.user
#             blog.save()
#             return redirect('home')
#         return render(request,'blog/updateblog.html',{"u_form":form})
#     form = BlogForm(instance=blogs)
#     return render(request,'blog/updateblog.html',{"u_form":form})

# def delete_blog(request,id):
#     blog = get_object_or_404(Blog,id =id)
#     if request.method == "POST":
#         blog.delete()
#         return redirect('home')
#     return redirect("home") 


@login_required
def update_blog(request, id):
    blog = get_object_or_404(Blog, id=id)
    if blog.author != request.user:
        # return HttpResponseForbidden("You are not allowed to edit this blog.")
        messages.error(request, "You are not allowed to edit this blog!")
        return redirect("home")  

    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            return redirect("home")
    else:
        form = BlogForm(instance=blog)
    return render(request, "blog/updateblog.html", {"u_form": form})

@login_required
def delete_blog(request, id):
    blog = get_object_or_404(Blog, id=id)
    if blog.author != request.user:
        messages.error(request, "You are not allowed to delete this blog!")
        return redirect("home")  

    if request.method == "POST":
        blog.delete()
        return redirect("profile")
    return render(request, "blog/deleteblog.html", {"blog": blog})