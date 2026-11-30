
from rest_framework import serializers
from .models import Resource


class ResourceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resource
        fields = [
            'id',
            'name',
            'resource_type',
            'location',
            'capacity',
            'description',
            'is_active',
            'created_at',
        ]
        read_only_fields = ['id', 'is_active']
