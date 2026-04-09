from django.contrib.auth.models import Group, User
from blog_app.models import Post
from rest_framework import serializers


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "groups"]


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id", "name"]

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "content",
            "author",
            "created_at",
            "updated_at",
            "published_at",
        ]

        extra_kwargs = {
            "author": {"read_only":True},
            "created_at":{"read_only":True},
            "updated_at":{"read_only":True},
            "published_at":{"read_only":True}
        }

