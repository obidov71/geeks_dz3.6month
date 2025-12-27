from django.urls import path, include
from .views import UserViewSet, PostViewSet
from rest_framework.routers import DefaultRouter

roiuter = DefaultRouter()
roiuter.register(r'users', UserViewSet)
roiuter.register(r'posts', PostViewSet)

urlpatterns = [
    path('', include(roiuter.urls)),
]