from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework import status as http_status
from .models import Task
from .serializers import TaskSerializer


@api_view(['POST'])
def create_task(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_all_tasks(request): 
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_task_by_id(request, id):
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = TaskSerializer(task)
    return Response(serializer.data)

@api_view(['PUT'])
def update_task(request, id):
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = TaskSerializer(task, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_task(request, id):   
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

    task.delete()
    return Response({"message": "Task deleted successfully"}, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_tasks_by_status(request, status):
    tasks = Task.objects.filter(status=status)
    
    if not tasks.exists():
        return Response({"message": f"No tasks with status '{status}' found."}, status=http_status.HTTP_404_NOT_FOUND)
    
    serializer = TaskSerializer(tasks, many=True)

    # Custom message based on status
    if status.lower() == 'pending':
        msg = "List of pending tasks:"
    elif status.lower() == 'done':
        msg = "List of completed tasks:"
    else:
        msg = f"List of tasks with status '{status}':"

    return Response({
        "message": msg,
        "data": serializer.data
    }, status=http_status.HTTP_200_OK)
