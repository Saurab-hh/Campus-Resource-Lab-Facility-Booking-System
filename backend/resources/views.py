from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Resource
from .serializers import ResourceSerializer


class IsAdminUser(IsAuthenticated):

    def has_permission(self, request, view):
        return (
            super().has_permission(request, view)
            and (
                request.user.is_staff
                or request.user.role == 'ADMIN'
            )
        )


# All users can view active resources
class ResourceListView(generics.ListAPIView):

    serializer_class = ResourceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Resource.objects.filter(
            is_active=True
        ).order_by('resource_type', 'name')


# Only Admin can create and view all resources
class ResourceListCreateView(generics.ListCreateAPIView):

    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAdminUser]


# Only Admin can update, view or deactivate a resource
class ResourceDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAdminUser]

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=['is_active'])