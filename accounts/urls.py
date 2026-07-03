from django.urls import path
from django.contrib.auth import views as auth_views

from .views import register, profile
from .forms import LoginForm
urlpatterns = [
    path(
        "register/",
        register,
        name="register"
    ),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
            authentication_form=LoginForm
        ),
    name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(
            next_page="/"
        ),
        name="logout"
    ),

    path(
        "profile/",
        profile,
        name="profile"
    ),
]