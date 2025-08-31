from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import BlogViewSet, blog_list, create_blog, update_blog, delete_blog

router = DefaultRouter()

router.register(r"blogs",  BlogViewSet)

urlpatterns = [
    path("blogs/",  blog_list,  name="blog_list"),
    path("create_blog/", create_blog,  name="create_blog"),
    path("update_blog/<int:pk>/",  update_blog,  name="update_blog"),
    path("delete_blog/<int:pk>/",  delete_blog, name="delete_blog"),

    path("blog_api/",  include(router.urls)),
]