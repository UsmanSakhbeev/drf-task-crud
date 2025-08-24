from django.urls import path

from .views import TaskDetailAPIView, TaskListCreateAPIView

urlpatterns = [
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),
    path('tasks/<uuid:id>/', TaskDetailAPIView.as_view(), name='task-detail'),
]
