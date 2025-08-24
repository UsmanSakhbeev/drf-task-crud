from rest_framework import serializers

from .models import Task


class TaskManualSerializer(serializers.Serializer):
    id = serializers.UUIDField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    title = serializers.CharField(max_length=150, allow_blank=False)
    description = serializers.CharField(allow_blank=False)
    status = serializers.ChoiceField(choices=Task.Status.choices)

    def validate_title(self, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise serializers.ValidationError('Название не может быть пустым.')
        instance = getattr(self, 'instance', None)
        qs = Task.objects.filter(title=cleaned)
        if instance is not None:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError('Задача с таким названием уже существует.')
        return cleaned

    def validate_description(self, value: str) -> str:
        if not value.strip():
            raise serializers.ValidationError('Описание не может быть пустым.')
        return value

    def create(self, validated_data: dict) -> Task:
        return Task.objects.create(**validated_data)

    def update(self, instance: Task, validated_data: dict) -> Task:
        for field in ("title", "description", "status"):
            if field in validated_data:
                setattr(instance, field, validated_data[field])
        instance.save()
        return instance
