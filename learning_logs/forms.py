"""
This was created by Torey Johnson
Purpose: Django ModelForm definitions for the learning_logs app in ICT 362 Lesson 14.
Maps user-submitted form inputs to the Topic and Entry database models.
"""

from django import forms

from .models import Topic, Entry


# Form for creating and validating new Topic records using subject1 and subject2
class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        # Match the exact field names defined in learning_logs/models.py
        fields = ['subject1', 'subject2']
        labels = {'subject1': 'Subject 1', 'subject2': 'Subject 2'}


# Form for creating and editing Entry records tied to a selected Topic
class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        # Leave the field label blank so the text area displays cleanly on the page
        labels = {'text': ''}
        # Customize the HTML textarea width to 80 columns for longer journal entries makes text more accessible
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}