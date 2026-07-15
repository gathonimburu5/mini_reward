from decimal import Decimal
from uuid import uuid4
from django.db import transaction
from apps.rewards.models import RewardAccount, RewardTransactions
from apps.wallet.models import Wallet
from services.wallet_services import WalletService
from apps.common.exceptions import InsufficientRewardPoints, InvalidRewardPoints
from .audit_service import AuditServices
from apps.audit.models import AuditLog

class RewardService:
    POINTS_PER_CURRENCY = 10

    @staticmethod
    @transaction.atomic
    def earn_points(user, points:int, description:str):
        reward_account = RewardAccount.objects.select_for_update().get(user=user)
        reward_account.available_points += points
        reward_account.save(update_fields=["available_points", "updated_at"])

        RewardTransactions.objects.create(
            reward_account=reward_account,
            transaction_type=RewardTransactions.EARN,
            points=points,
            description=description
        )

        # register audit logs
        AuditServices.log(
            user=user,
            action=AuditLog.Action.EARN_POINTS,
            description="reward points earned",
            metadata={
                "points":points,
                "balance":reward_account.available_points
            }
        )

        return reward_account

    @staticmethod
    @transaction.atomic
    def redeem_points(user, points:int):
        reward_account = RewardAccount.objects.select_for_update().get(user=user)
        wallet = Wallet.objects.select_for_update().get(user=user)

        if points <= 0:
            raise InvalidRewardPoints()

        if reward_account.available_points < points:
            raise InsufficientRewardPoints()

        amount = Decimal(points) / Decimal(RewardService.POINTS_PER_CURRENCY)

        reward_account.available_points -= points
        reward_account.save(update_fields=["available_points", "updated_at"])

        RewardTransactions.objects.create(
            reward_account=reward_account,
            transaction_type=RewardTransactions.REDEEM,
            points=points,
            description="Reward redemption",
        )

        WalletService.credit_wallet(
            wallet=wallet,
            amount=amount,
            reference=str(uuid4()),
            description=f"Redeemed {points} reward points",
        )

        # register audit logs here
        AuditServices.log(
            user=user,
            action=AuditLog.Action.REDEEM_POINTS,
            description="reward points redeemed",
            metadata={
                "redeemed_points":points,
                "remaining_points":reward_account.available_points,
                "credited_amount":str(amount)
            }
        )

        return {
            "wallet_balance": wallet.balance,
            "remaining_points": reward_account.available_points,
            "credited_amount": amount
        }

    @staticmethod
    def get_balance(user):
        reward_account = RewardAccount.objects.get(user=user)
        return reward_account.available_points

