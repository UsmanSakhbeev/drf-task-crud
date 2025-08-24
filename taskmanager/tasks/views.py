from uuid import UUID

from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Task
from .serializers import TaskManualSerializer


class TaskListCreateAPIView(APIView):
    @extend_schema(
        summary="List tasks",
        responses={200: TaskManualSerializer(many=True)},
    )
    def get(self, request):
        qs = Task.objects.all().order_by('-created_at')
        data = TaskManualSerializer(qs, many=True).data
        return Response(data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create task",
        request=TaskManualSerializer,
        responses={201: TaskManualSerializer},
    )
    def post(self, request):
        serializer = TaskManualSerializer(data=request.data)
        if serializer.is_valid():
            task = serializer.save()
            return Response(TaskManualSerializer(task).data,
                            status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskDetailAPIView(APIView):
    def get_object(self, id: UUID) -> Task:
        return get_object_or_404(Task, pk=id)

    @extend_schema(summary="Retrieve task",
                   responses={200: TaskManualSerializer})
    def get(self, request, id):
        task = self.get_object(id)
        return Response(TaskManualSerializer(task).data,
                        status=status.HTTP_200_OK)


    @extend_schema(summary="Update task (PUT)",
                   request=TaskManualSerializer,
                   responses={200: TaskManualSerializer})
    def put(self, request, id):
        task = self.get_object(id)
        serializer = TaskManualSerializer(instance=task, data=request.data)
        if serializer.is_valid():
            task = serializer.save()
            return Response(TaskManualSerializer(task).data,
                            status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(summary="Partial update (PATCH)",
                   request=TaskManualSerializer,
                   responses={200: TaskManualSerializer})
    def patch(self, request, id):
        task = self.get_object(id)
        serializer = TaskManualSerializer(instance=task,
                                          data=request.data, partial=True)
        if serializer.is_valid():
            task = serializer.save()
            return Response(TaskManualSerializer(task).data,
                            status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(summary="Delete task", responses={204: None})
    def delete(self, request, id):
        task = self.get_object(id)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
