from rest_framework.routers import DefaultRouter
from .views import BookViewSet

lib_router=DefaultRouter()
lib_router.register('book',BookViewSet)
