from django.urls import path
from . import views 

urlpatterns = [
    path('tasks/create/', views.create_task, name='create_task'),
    path('tasks/', views.get_all_tasks, name='get_all_tasks'), 
    path('tasks/<id>/', views.get_task_by_id, name='get_task_by_id'),
    path('tasks/<id>/update/', views.update_task, name='update_task'),
    path('tasks/<id>/delete/', views.delete_task, name='delete_task'),
    path('tasks/status/<status>/', views.get_tasks_by_status, name='get_tasks_by_status'),
]