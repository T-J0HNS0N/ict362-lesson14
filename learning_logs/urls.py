"""
This was created by Torey Johnson
Purpose: URL routing configuration for the learning_logs app in ICT 362 Lesson 14.
Maps incoming URL paths to their corresponding view functions in views.py.
"""

from django.urls import path

from . import views

# Maps the home page, topics list, individual topic pages, and new topic/entry forms
app_name = 'learning_logs'
urlpatterns = [
    # Home page route rendered by views.index
    path('', views.index, name='index'),
    # Topics list route rendered by views.topics
    path('topics/', views.topics, name='topics'),
    # Single-topic detail route displaying entries for a given topic_id via views.topic
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    # Page for adding a new topic via TopicForm in views.new_topic
    path('new_topic/', views.new_topic, name='new_topic'),
    # Page for adding a new entry to a specific topic via EntryForm in views.new_entry
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
]