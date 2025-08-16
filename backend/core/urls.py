from django.urls import path
from .views import (
    RegisterView, 
    LoginView, 
    LogoutView, 
    UserProfileView, 
    TokenRefreshView,
    PasswordChangeView,
    protected_view
)

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('auth/profile/', UserProfileView.as_view(), name='profile'),
    path('auth/change-password/', PasswordChangeView.as_view(), name='change_password'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/protected/', protected_view, name='protected'),
] 