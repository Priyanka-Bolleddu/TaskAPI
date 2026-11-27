from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = '__all__'

    def validate_title(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "must not be empty"
            )

        return value

    def validate_description(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "must not be empty"
            )

        return value

    def validate_priority(self, value):

        valid_priorities = [
            'low',
            'medium',
            'high'
        ]

        if value not in valid_priorities:
            raise serializers.ValidationError(
                "must be low, medium, or high"
            )

        return value