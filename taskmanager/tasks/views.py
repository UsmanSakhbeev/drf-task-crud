from uuid import UUID

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Task
from .serializers import TaskManualSerializer


class TaskListCreateAPIView(APIView):
    def get(self, request):
        qs = Task.objects.all().order_by('-created_at')
        data = TaskManualSerializer(qs, many=True).data
        return Response(data, status=status.HTTP_200_OK)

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

    def get(self, request, id):
        task = self.get_object(id)
        return Response(TaskManualSerializer(task).data,
                        status=status.HTTP_200_OK)

    def put(self, request, id):
        task = self.get_object(id)
        serializer = TaskManualSerializer(instance=task, data=request.data)
        if serializer.is_valid():
            task = serializer.save()
            return Response(TaskManualSerializer(task).data,
                            status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, id):
        task = self.get_object(id)
        serializer = TaskManualSerializer(instance=task,
                                          data=request.data, partial=True)
        if serializer.is_valid():
            task = serializer.save()
            return Response(TaskManualSerializer(task).data,
                            status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        task = self.get_object(id)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
