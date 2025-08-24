from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Client, Project

User = get_user_model()

class UserBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]

class ClientListSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(source="created_by.username")
    class Meta:
        model = Client
        fields = ["id", "client_name", "created_at", "created_by"]

class ProjectBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "project_name"]

class ClientDetailSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(source="created_by.username")
    projects = ProjectBriefSerializer(many=True, read_only=True)
    class Meta:
        model = Client
        fields = ["id", "client_name", "projects", "created_at", "created_by", "updated_at"]

class ClientCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["id", "client_name"]

class ProjectSerializer(serializers.ModelSerializer):
    client = serializers.CharField(source="client.client_name", read_only=True)
    users = UserBriefSerializer(many=True, read_only=True)
    class Meta:
        model = Project
        fields = ["id", "project_name", "client", "users", "created_at"]

class ProjectCreateSerializer(serializers.ModelSerializer):
    users = serializers.ListField(child=serializers.IntegerField(), write_only=True)
    class Meta:
        model = Project
        fields = ["id", "project_name", "users"]
    def validate_users(self, value):
        if not value:
            return []
        not_found, users = [], []
        for uid in value:
            try:
                users.append(User.objects.get(pk=uid))
            except User.DoesNotExist:
                not_found.append(uid)
        if not_found:
            raise serializers.ValidationError(f"User IDs not found: {not_found}")
        return [u.id for u in users]
    def create(self, validated_data):
        request = self.context["request"]
        client = self.context["client"]
        user_ids = validated_data.pop("users", [])
        project = Project.objects.create(client=client, created_by=request.user, **validated_data)
        if user_ids:
            project.users.set(User.objects.filter(id__in=user_ids))
        return project
