from rest_framework import permissions


class IsProjectOwnerOrMember(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return (obj.owner == request.user) or (request.user in obj.members.all())


class IsTaskOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ["PUT", "PATCH"]:
            return obj.created_by == request.user
        if request.method == "DELETE":
            return obj.created_by == request.user
        return True
