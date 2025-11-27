from rest_framework import serializers
from .models import User, Address


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "phone", "is_customer", "is_admin"]

class AddressSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = Address
        fields = [
            "id",
            "user",
            "full_name",
            "line1",
            "line2",
            "city",
            "state",
            "country",
            "postal_code",
            "phone",
            "is_default",
        ]