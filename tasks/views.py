from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from datetime import date

from .models import Task
from .serializers import TaskSerializer
from .errors import error_response, serializer_errors
from .ai import (
    parse_task_text,
    break_down_task
)
import json
from .idempotency import (
    IDEMPOTENCY_STORE
)
from .idempotency_helpers import (
    get_request_body
)


class TaskViewSet(viewsets.ModelViewSet):

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    def create(self, request, *args, **kwargs):

        key = request.headers.get(
        "Idempotency-Key"
        )

        body = get_request_body(
            request.data
        )

        if key:

            if key in IDEMPOTENCY_STORE:

                stored = IDEMPOTENCY_STORE[key]

                if stored["body"] != body:

                    return error_response(
                        code="IDEMPOTENCY_CONFLICT",
                        message="Key already used with different body",
                        details=[],
                        status_code=422
                    )

                return Response(
                    stored["response"]
                )

        serializer = self.get_serializer(
            data=request.data
        )

        if not serializer.is_valid():
            return error_response(
                code="VALIDATION_ERROR",
                message="Validation failed",
                details=serializer_errors(
                    serializer.errors
                ),
                status_code=status.HTTP_400_BAD_REQUEST
            )

        serializer.save()
        response_data = serializer.data,

        if key:
            IDEMPOTENCY_STORE[key] = {
                "body": body,
                "response": response_data
            }

        return Response(
            response_data,
            status=status.HTTP_201_CREATED
        )

    def update(self, request, *args, **kwargs):

        try:
            task = self.get_object()

        except Exception:
            return error_response(
                code="NOT_FOUND",
                message="Task not found",
                details=[],
                status_code=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(
            task,
            data=request.data
        )

        if not serializer.is_valid():
            return error_response(
                code="VALIDATION_ERROR",
                message="Validation failed",
                details=serializer_errors(
                    serializer.errors
                ),
                status_code=status.HTTP_400_BAD_REQUEST
            )

        serializer.save()

        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):

        try:
            task = self.get_object()

        except Exception:
            return error_response(
                code="NOT_FOUND",
                message="Task not found",
                details=[],
                status_code=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(
            task,
            data=request.data,
            partial=True
        )

        if not serializer.is_valid():
            return error_response(
                code="VALIDATION_ERROR",
                message="Validation failed",
                details=serializer_errors(
                    serializer.errors
                ),
                status_code=status.HTTP_400_BAD_REQUEST
            )

        serializer.save()

        return Response(serializer.data)

    def retrieve(self, request, *args, **kwargs):

        try:
            task = self.get_object()

        except Exception:
            return error_response(
                code="NOT_FOUND",
                message="Task not found",
                details=[],
                status_code=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(task)

        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):

        try:
            task = self.get_object()

        except Exception:
            return error_response(
                code="NOT_FOUND",
                message="Task not found",
                details=[],
                status_code=status.HTTP_404_NOT_FOUND
            )

        task.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

    @action(
        detail=False,
        methods=['post'],
        url_path='from-text'
    )
    def from_text(self, request):

        text = request.data.get("text")

        if not text:
            return error_response(
                code="VALIDATION_ERROR",
                message="Text is required",
                details=[
                    {
                        "field": "text",
                        "issue": "This field is required"
                    }
                ],
                status_code=400
            )

        try:
            parsed_data = parse_task_text(
                text,
                date.today()
            )

        except Exception:
            return error_response(
                code="PARSER_ERROR",
                message="Parser failed",
                details=[],
                status_code=502
            )

        serializer = TaskSerializer(
            data=parsed_data
        )

        if not serializer.is_valid():
            return error_response(
                code="BAD_PARSER_OUTPUT",
                message="Parser returned invalid data",
                details=serializer_errors(
                    serializer.errors
                ),
                status_code=502
            )

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    @action(
        detail=True,
        methods=['get', 'post']
    )
    def subtasks(self, request, pk=None):

        parent_task = self.get_object()

        if request.method == "GET":

            serializer = TaskSerializer(
                parent_task.subtasks.all(),
                many=True
            )

            return Response(serializer.data)

        if request.method == "POST":

            if parent_task.parent:
                return error_response(
                    code="VALIDATION_ERROR",
                    message="Subtasks cannot have their own subtasks",
                    details=[],
                    status_code=400
                )

            data = request.data.copy()

            data["parent"] = parent_task.id

            serializer = TaskSerializer(
                data=data
            )

            if not serializer.is_valid():

                return error_response(
                    code="VALIDATION_ERROR",
                    message="Validation failed",
                    details=serializer_errors(
                        serializer.errors
                    ),
                    status_code=400
                )

            serializer.save()

            return Response(
                serializer.data,
                status=201
            )

    @action(
        detail=True,
        methods=['post']
    )
    def breakdown(self, request, pk=None):

        task = self.get_object()

        if task.parent:
            return error_response(
                code="VALIDATION_ERROR",
                message="Cannot break down a subtask",
                details=[],
                status_code=400
            )

        generated_tasks = break_down_task(task)

        serializers_to_save = []

        for item in generated_tasks:

            item["parent"] = task.id

            serializer = TaskSerializer(
                data=item
            )

            if not serializer.is_valid():

                return error_response(
                    code="VALIDATION_ERROR",
                    message="Generated subtask invalid",
                    details=serializer_errors(
                        serializer.errors
                    ),
                    status_code=400
                )

            serializers_to_save.append(
                serializer
            )

        for serializer in serializers_to_save:
            serializer.save()

        return Response(
            {
                "created": len(
                    serializers_to_save
                )
            },
            status=201
        )