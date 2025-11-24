from  django.urls import path, include
from .routers import lib_router
from .views import *

urlpatterns = [
    path('next/', include(lib_router.urls)),
    path('laptop/', LaptopListCreate.as_view()),
    path('laptop/<int:pk>/', LaptopRetrieveUpdateDestroy.as_view()),
]

