# backend/tasks/views.py
from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "Admin":
            
            return Task.objects.filter(assigned_by=user).order_by("-created_at")
        else:
            
            return Task.objects.filter(assigned_to=user).order_by("-created_at")

    def perform_create(self, serializer):
        # Save who assigned this task
        serializer.save(assigned_by=self.request.user)

    @action(detail=True, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def report(self, request, pk=None):
        task = get_object_or_404(Task, pk=pk)
        if task.status != "Completed":
            return Response({"detail": "Report only available for completed tasks."}, status=400)
        serializer = self.get_serializer(task)
        return Response(serializer.data)
