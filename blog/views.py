from django.shortcuts import render, redirect, get_object_or_404
from.models import Blog
from.forms import BlogForm
from.serializers import BlogSerializer
from rest_framework import viewsets


#Blog REST FRAMEWORK:
class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

#Blog CRUD:

def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request,  "blog_list.html",  {"blogs": blogs})

def create_blog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("blog_list")
    else:
        form = BlogForm()
    return render(request,  "create_blog.html",  {"form": form})

def update_blog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES,  instance=blog)
        if form.is_valid():
            form.save()
            return redirect("blog_list")
    else:
        form = BlogForm(instance=blog)
    return render(request,  "update_blog.html",  {"form": form})


def delete_blog(request,  pk):
    blog = get_object_or_404(Blog,  pk=pk)
    if request.method == "POST":
        blog.delete()
        return redirect("blog_list")
    return render(request,  "delete_blog.html",  {"blog": blog})

