from rest_framework import serializers
from .models import Dealer, Review, CarMake
from django.contrib.auth.models import User

class DealerSerializer(serializers.ModelSerializer):
    class Meta: model = Dealer; fields = "__all__"

class ReviewSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    class Meta: model = Review; fields = ["id", "dealer", "username", "rating", "text", "created_at"]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta: model = User; fields = ["username", "first_name", "last_name", "email", "password"]
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class CarMakeSerializer(serializers.ModelSerializer):
    class Meta: model = CarMake; fields = "__all__"
