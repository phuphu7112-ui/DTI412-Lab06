
from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import InternshipRequest


User = get_user_model()


# Challenge A: Nested Student Serializer
class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["username", "email", "role"]

    def get_role(self, obj):
        return getattr(obj, "role", "student")


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = [
            "id",
            "student",
            "company_name",
            "position",
            "start_date",
            "end_date",
            "status",
            "created_at",
        ]

        read_only_fields = ["id", "status", "created_at"]

    # Challenge C: Date Validation
    def validate(self, data):
        start_date = data.get("start_date")
        end_date = data.get("end_date")

        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError(
                "Start date must be earlier than end date."
            )

        return data
