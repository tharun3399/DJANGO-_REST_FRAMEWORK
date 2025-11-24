
from django.contrib import admin
from django.urls import path,include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



urlpatterns = [

    path('admin/', admin.site.urls),
    path('details/',include('Students.urls')),
    path('library/',include('Library.urls')),
    path('auth/',include('Authentication.urls')),
    path('obtain/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh')
]

