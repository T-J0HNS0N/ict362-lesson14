"""
This was created by Torey Johnson
Purpose: App-level URL configuration for accounts in ICT 362 Lesson 14.
Routes login requests to Django's built-in LoginView using the registration/login.html template.
"""

from django.contrib.auth import views as auth_views
from django.urls import path

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
]