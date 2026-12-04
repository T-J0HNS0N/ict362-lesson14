"""
This was created by Torey Johnson
Purpose: View functions for the learning_logs app in ICT 362 Lesson 14.
Handles rendering pages and processing TopicForm submissions for topics and entries. Modified from Lesson 13 copied via kernel.
"""
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

from .models import Topic
from .forms import TopicForm, EntryForm


def index(request):
    """Show the home page for Learning Log."""
    # Renders the main landing page template
    return render(request, "learning_logs/index.html")


def topics(request):
    """Show all topics."""
    # Queries topics ordered chronologically by date_added
    topics = Topic.objects.order_by("date_added")
    context = {"topics": topics}
    return render(request, "learning_logs/topics.html", context)


def topic(request, topic_id):
    """Show a single topic and all its entries."""
    # Retrieves the requested topic and its related entries in reverse chronological order
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by("-date_added")
    context = {
        "topic": topic,
        "subject1": topic.subject1,
        "subject2": topic.subject2,
        "entries": entries,
    }
    return render(request, "learning_logs/topic.html", context)


def new_topic(request):
    """Add a new topic."""
    if request.method != "POST":
        # No POST data submitted; render a blank TopicForm
        form = TopicForm()
    else:
        # Process submitted POST data and redirect to the topics list when valid
        form = TopicForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect("learning_logs:topics")

    context = {"form": form}
    return render(request, "learning_logs/new_topic.html", context)


def new_entry(request, topic_id):
    """Add a new entry for a particular topic."""
    topic = Topic.objects.get(id=topic_id)

    if request.method != "POST":
        # Display a blank EntryForm for GET requests
        form = EntryForm()
    else:
        # Attach the saved Entry to the target topic before committing to the database
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect("learning_logs:topic", topic_id=topic_id)

    context = {"topic": topic, "form": form}
    return render(request, "learning_logs/new_entry.html", context)


def register(request):
    """Register a new user."""
    if request.method != "POST":
        # Display a blank UserCreationForm for GET requests
        form = UserCreationForm()
    else:
        # Validate and save the new user account, sign them in, and redirect home
        form = UserCreationForm(data=request.POST)
        if form.is_valid():
            new_user = form.save()
            login(request, new_user)
            return redirect("learning_logs:index")

    context = {"form": form}
    return render(request, "learning_logs/register.html", context)
