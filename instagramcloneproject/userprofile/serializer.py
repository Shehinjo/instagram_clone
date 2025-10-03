from rest_framework import serializers
from .models import profile

class profile_serializer(serializers.ModelSerializer):
    class Meta:
        model=profile
        fields='__all__'
