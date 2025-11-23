from rest_framework import serializers
from django.contrib.auth import get_user_model
from agencies.models import Agency

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'agency']
        read_only_fields = ['role', 'agency']

class RegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    agency_name = serializers.CharField(write_only=True)
    country = serializers.CharField(write_only=True, required=False)
    industry = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'agency_name', 'country', 'industry']

    def create(self, validated_data):
        agency_name = validated_data.pop('agency_name')
        country = validated_data.pop('country', 'India')
        industry = validated_data.pop('industry', '')
        password = validated_data.pop('password')

        # Create User
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.role = User.OWNER
        user.save()

        # Create Agency
        agency = Agency.objects.create(
            name=agency_name,
            country=country,
            industry=industry,
            owner=user
        )

        # Link user to agency
        user.agency = agency
        user.save()

        return user
