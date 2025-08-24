from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Client, Project
from .serializers import (
    ClientListSerializer, ClientDetailSerializer, ClientCreateUpdateSerializer,
    ProjectSerializer, ProjectCreateSerializer
)

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.select_related("created_by").all().order_by("id")
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "list":
            return ClientListSerializer
        if self.action == "retrieve":
            return ClientDetailSerializer
        if self.action in ["create", "update", "partial_update"]:
            return ClientCreateUpdateSerializer
        return ClientDetailSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=["post"], url_path="projects")
    def create_project(self, request, pk=None):
        client = get_object_or_404(Client, pk=pk)
        serializer = ProjectCreateSerializer(data=request.data, context={"request": request, "client": client})
        serializer.is_valid(raise_exception=True)
        project = serializer.save()
        out = ProjectSerializer(project, context={"request": request})
        return Response(out.data, status=status.HTTP_201_CREATED)

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Project.objects.select_related("client").filter(users=self.request.user).order_by("id")
