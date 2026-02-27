from rest_framework import serializers
from blog.models import Blog
from rest_framework.serializers import ValidationError


class BlogSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Blog
        fields = [
            "id",
            "title",
            "author",
            "content",
            "image",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def validate_title(self, value):
        if len(value) < 5:
            raise ValidationError(
                "Title must be at least 5 characters."
            )
        return value

    def validate_content(self, value):
        if len(value) < 20:
            raise ValidationError(
                "Content must be at least 20 characters."
            )
        return value