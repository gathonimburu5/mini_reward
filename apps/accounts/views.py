from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer
from drf_spectacular.utils import extend_schema
from services.audit_service import AuditServices
from apps.audit.models import AuditLog

@extend_schema(
    tags=["Authentication"],
    summary="Register a new user",
    description="Creates a new user account",
    request=RegisterSerializer,
    responses={
        201:None
    }
)
class RegisterView(APIView):
    permission_classes=[AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # register audit logs
        AuditServices.log(
            user=user,
            action=AuditLog.Action.REGISTER,
            description=f"user {user.username} registered successfully",
            metadata={
                "user_id":user.id,
                "username":user.username,
                "email":user.email
            }
        )

        return Response({ "message":"Account created successfully" }, status=status.HTTP_201_CREATED)