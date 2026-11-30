from django.urls import path

from .views import (
    ResourceListView,
    ResourceListCreateView,
    ResourceDetailView,
)

urlpatterns = [
    # Active resources for authenticated users
    path(
        'resources/',
        ResourceListView.as_view(),
        name='resource-list'
    ),

    # Admin: create resource and view all resources
    path(
        'admin/resources/',
        ResourceListCreateView.as_view(),
        name='admin-resource-list-create'
    ),

    # Admin: view, update or deactivate a specific resource
    path(
        'admin/resources/<int:pk>/',
        ResourceDetailView.as_view(),
        name='admin-resource-detail'
    ),
]