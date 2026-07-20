from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from services.reward_services import RewardService
from .serializers import EarnPointsSerializer, RedeemPointsSerializer, RewardTransactionSerializer, RewardBalanceSerializer
from apps.rewards.models import RewardTransactions
from drf_spectacular.utils import extend_schema


class EarnPointsView(APIView):
    permission_classes=[IsAuthenticated]

    @extend_schema(
        request=EarnPointsSerializer,
        responses={200: EarnPointsSerializer},
        description="create earn points"
    )
    def post(self, request):
        serializer = EarnPointsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        reward = RewardService.earn_points(
            user=request.user,
            points=serializer.validated_data["points"],
            description=serializer.validated_data["description"]
        )

        return Response({ "message":"points earned successfully", "available_points":reward.available_points }, status=status.HTTP_200_OK)


class RedeemPointView(APIView):
    permission_classes=[IsAuthenticated]

    @extend_schema(
        request=RedeemPointsSerializer,
        responses={200:RedeemPointsSerializer},
        description="create redeem point"
    )
    def post(self, request):
        serializer = RedeemPointsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = RewardService.redeem_points(
            user=request.user,
            points=serializer.validated_data["points"],
        )

        return Response(result)

class RewardBalanceView(APIView):
    permission_classes=[IsAuthenticated]

    @extend_schema(responses=RewardBalanceSerializer)
    def get(self, request):
        balance = RewardService.get_balance(request.user)
        return Response({"available_points":balance})

class RewardHistoryView(APIView):
    permission_classes=[IsAuthenticated]

    @extend_schema(
        responses=RewardTransactionSerializer(many=True)
    )
    def get(self, request):
        transactions = RewardTransactions.objects.filter(reward_account=request.user.reward_account)
        serializer = RewardTransactionSerializer(transactions, many=True)
        return Response(serializer.data)

