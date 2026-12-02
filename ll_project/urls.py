"""
This was created by Torey Johnson
Purpose: Project-level URL configuration for ll_project in ICT 362 Lesson 14.
Routes admin requests to Django admin and delegates app URLs to learning_logs.urls.
"""

from django.contrib import admin
from django.urls import path, include

# Top-level URL patterns for the ll_project Django site
urlpatterns = [
    # Built-in Django administration site route
    path("admin/", admin.site.urls),
    # Includes all routes from learning_logs/urls.py (index, topics, topic, new_topic, new_entry)
    path("", include("learning_logs.urls")),
]