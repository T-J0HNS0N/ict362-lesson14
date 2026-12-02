"""
This was created by Torey Johnson
Purpose: URL routing configuration for the learning_logs app in ICT 362 Lesson 14.
Maps incoming URL paths to their corresponding view functions in views.py.
"""

from django.urls import path

from . import views

app_name = "learning_logs"
urlpatterns = [
    path("", views.index, name="index"),
    path("topics/", views.topics, name="topics"),
    path("topics/<int:topic_id>/", views.topic, name="topic"),
    path("new_topic/", views.new_topic, name="new_topic"),
    path("new_entry/<int:topic_id>/", views.new_entry, name="new_entry"),
    path("register/", views.register, name="register"),
]