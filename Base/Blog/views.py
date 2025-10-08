from django.shortcuts import render,redirect
from .models import Blog
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import BlogForm
from .models import *
# Create your views here.
# def index(request):
#     blogs=Blog.objects.all()
#     return render(request,'index.html',{'blogs':blogs})
# def index(request):
#     blogs = Blog.objects.all()
#     categories = Category.objects.all()  
#     return render(request, 'index.html', {
#         'blogs': blogs,
#         'categories': categories  
#     })
def index(request):
    category_id = request.GET.get('category')
    
    if category_id:
        blogs = Blog.objects.filter(category_id=category_id)
    else:
        blogs = Blog.objects.all()
        
    categories = Category.objects.all()
    
    return render(request, 'index.html', {
        'blogs': blogs,
        'categories': categories
    })
def blog_details(request,id):
    blog=get_object_or_404(Blog,id=id)
    return render(request,'blog_details.html',{'blog':blog})
# ,{'blog':blog}
# SIGNUP
@login_required
def add_blog(request):
    if request.method == 'POST':
        form=BlogForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form=BlogForm()
    return render(request, 'add_blog.html', {'form': form})
# update blog
@login_required
def update_blog(request,id):
    blog=get_object_or_404(Blog,id=id)
    if request.method=='POST':
        form=BlogForm(request.POST,request.FILES,instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request,"Blog Updated Succesfully")
            return redirect('blog_details', id=blog.id)
    else:
        form=BlogForm(instance=blog)
    return render(request, 'update_blog.html', {'form': form, 'blog': blog})
#delete blog
@login_required
def delete_blog(request,id):
    blog = get_object_or_404(Blog, id=id)
    if request.method == 'POST':
        blog.delete()
        messages.success(request, "Blog deleted successfully.")
        return redirect('index') 
    return render(request, 'delete_blog.html', {'blog': blog})

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        user = User.objects.create_user(username=username, password=password1)
        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")

    return render(request, "signup.html")
# login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")
            # update this add Blog page
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")
# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("index")#change this to index