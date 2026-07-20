from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from apps.common.responses import ApiResponse
from .serializers import (WalletSerializer, WalletTransactionSerializer)
from drf_spectacular.utils import extend_schema

class WalletBalanceView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        serializer = WalletSerializer(request.user.wallet_account)
        return ApiResponse.success("wallet balance", serializer.data)

class WalletHistoryView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        serializer = WalletTransactionSerializer(request.user.wallet_account.wallet_transactions.all(), many=True)
        return ApiResponse.success("wallet history", serializer.data)