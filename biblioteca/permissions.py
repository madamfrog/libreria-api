from rest_framework import permissions

class EsPropietarioObjetoGuardian(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.has_perm('change_libro', obj) or request.user.has_perm('delete_libro', obj)