from rest_framework import serializers
from .models import instagram_users

class serializer (serializers.ModelSerializer):
    class meta:
        model = instagram_users
        fields='__all__'
