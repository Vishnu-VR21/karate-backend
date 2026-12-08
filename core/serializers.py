from rest_framework import serializers
from .models import *

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = [
            "id",
            "name",
            "email",
            "mobile",
            "message",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

class KatasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Katas
        fields = [
            "id",
            "name",
            "image",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Gallery
        fields = [
            "id",
            "name",
            "image",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

class AssociateMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssociateMember
        fields = [
            "id",
            "name",
            "image",
            "role",
            "description",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = [
            "id",
            "description",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

class AffiliationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Affiliation
        fields = [
            "id",
            "name",
            "image",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]