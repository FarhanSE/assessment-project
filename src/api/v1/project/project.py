from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from projects.models import Project, User
from projects.permissions import IsProjectOwnerOrMember
from projects.serializers.project import ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsProjectOwnerOrMember]

    def get_queryset(self):
        return Project.objects.filter(is_deleted=False)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_destroy(self, instance):
        instance.soft_delete()

    @action(detail=True, methods=["post"], url_path="add-members")
    def add_members(self, request, pk=None):
        project = self.get_object()

        if project.owner != request.user:
            return Response(
                {"detail": "Only project owner can add members."}, status=403
            )

        member_ids = request.data.get("members", [])
        users = User.objects.filter(id__in=member_ids)

        project.members.add(*users)
        return Response({"detail": f"{users.count()} members added."})
