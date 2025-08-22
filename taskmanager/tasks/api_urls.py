from django.urls import include, path
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
# router.register('tasks', TaskViewSet, basename='task')  # подключим позже

urlpatterns = [
    path('', include(router.urls)),
]
