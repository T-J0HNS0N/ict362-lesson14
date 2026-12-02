"""
This was created by Torey Johnson
Purpose: View functions for the learning_logs app in ICT 362 Lesson 14.
Handles rendering pages and processing TopicForm submissions for topics and entries. Modified from Lesson 13 copied via kernel.
"""
# learning_logs
from django.shortcuts import render, redirect

from .models import Topic
from .forms import TopicForm, EntryForm


def index(request):
    """Show the home page for Learning Log."""
    return render(request, 'learning_logs/index.html')


def topics(request):
    """Show all topics."""
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)


def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {
        'topic': topic,
        'subject1': topic.subject1,
        'subject2': topic.subject2,
        'entries': entries,
    }
    # Looked at the instructions again after the update and needed to add a page (topic.html):
    # change the rendered template below from 'learning_logs/topics.html' to 'learning_logs/topic.html'.
    return render(request, 'learning_logs/topic.html', context)


# Display a blank TopicForm on GET requests or validate and save a new Topic on POST
def new_topic(request):
    """Add a new topic."""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = TopicForm()
    else:
        # POST data submitted; process data.
        form = TopicForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topics')

    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)


# Display a blank EntryForm on GET requests or attach a valid POST submission to the selected Topic
def new_entry(request, topic_id):
    """Add a new entry for a particular topic."""
    topic = Topic.objects.get(id=topic_id)

    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = EntryForm()
    else:
        # POST data submitted; process data.
        form = EntryForm(data=request.POST)
        if form.is_valid():
            # Commit=False creates the Entry instance without saving until topic is assigned
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    # Display a blank or invalid form.
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)