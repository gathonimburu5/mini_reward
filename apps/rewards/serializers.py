from rest_framework import serializers
from apps.rewards.models import RewardAccount, RewardTransactions

class EarnPointsSerializer(serializers.Serializer):
    points = serializers.IntegerField(min_value=1)
    description = serializers.ChoiceField(max_length=255)

class RedeemPointsSerializer(serializers.Serializer):
    points = serializers.IntegerField(min_value=1)

class RewardBalanceSerializer(serializers.Serializer):
    class Meta:
        model=RewardAccount
        fields=("available_points")

class RewardTransactionSerializer(serializers.Serializer):
    class Meta:
        model=RewardTransactions
        fields=(
            "id", "transaction_type", "amount", "reference", "description", "created_at"
        )