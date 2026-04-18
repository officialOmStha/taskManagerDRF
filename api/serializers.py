from rest_framework import serializers
from .models import Project, Task
from django.contrib.auth import get_user_model

User = get_user_model()


# =========================
# REGISTER
# =========================
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['email', 'name', 'password']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


# =========================
# PROJECT
# =========================
class ProjectSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.email")

    members = serializers.SlugRelatedField(
        many=True,
        queryset=User.objects.all(),
        slug_field="email",
        required=False
    )

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "owner",
            "members",
            "created_at",
            "updated_at"
        ]


# =========================
# TASK
# =========================
class TaskSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.email")

    project = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all()
    )

    assigned_to = serializers.SlugRelatedField(
        queryset=User.objects.all(),
        slug_field="email",
        required=False,
        allow_null=True
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "project",
            "created_by",
            "assigned_to",
            "status",
            "priority",
            "due_date",
            "created_at",
            "updated_at"
        ]