from django import forms
from.models import Blog


class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog 
        fields = ["title",  "description",  "like_count",  "view_count",  "owner",   "comment",  "image"]

