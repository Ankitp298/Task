from django import forms
from blog.models import Blog
from django.forms import ValidationError

class BlogForm(forms.ModelForm):
    
    class Meta:
        model = Blog
        fields = ('title','content','image')
    
    def clean_title(self):
        title = self.cleaned_data.get("title")

        if not title or title.strip() == "":
            raise ValidationError("Title field cannot be empty.")

        if len(title) < 5:
            raise ValidationError("Title must contain at least 5 characters.")

        return title

    def clean_content(self):
        content = self.cleaned_data.get("content")

        if not content or content.strip() == "":
            raise ValidationError("Content field cannot be empty.")

        if len(content) < 20:
            raise ValidationError("Content must contain at least 20 characters.")

        return content
