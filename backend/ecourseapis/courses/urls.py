from django.urls import path, include
from rest_framework.routers import DefaultRouter

from courses import views

r = DefaultRouter()
r.register('categories', views.CategoryViewSet)
r.register('tags', views.TagViewSet)
r.register('courses', views.CourseViewSet)
r.register('lessons', views.LessonViewSet)
r.register('users', views.UserViewSet)
r.register('comments', views.CommentViewSet)

urlpatterns = [
    path('', include(r.urls))
]