# backend/tasks/serializers.py
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    assigned_by_username = serializers.CharField(source="assigned_by.username", read_only=True)
    assigned_to_username = serializers.CharField(source="assigned_to.username", read_only=True)

    class Meta:
        model = Task
        fields = [
            "id", "title", "description", "status", "deadline",
            "assigned_to", "assigned_by", "assigned_to_username", "assigned_by_username",
            "created_at", "updated_at"
        ]
        read_only_fields = ("created_at", "updated_at", "assigned_by")
