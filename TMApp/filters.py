import django_filters
from django_filters import CharFilter

from django import forms

from TMApp.models import Task


class TaskFilter(django_filters.FilterSet):
    title = CharFilter(field_name='title', label='', lookup_expr='icontains', widget=forms.TextInput(
        {'placeholder': 'search', 'class': 'form-contorl',}))


    class Meta:
        model = Task
        fields = ('title',)