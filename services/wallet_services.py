from decimal import Decimal
from apps.wallet.models import Wallet, WalletTransaction
from .audit_service import AuditServices
from apps.audit.models import AuditLog

class WalletService:
    @staticmethod
    def credit_wallet(wallet: Wallet, amount: Decimal, reference: str, description: str = ""):
        wallet.balance += amount
        wallet.save(update_fields=["balance", "updated_at"])

        WalletTransaction.objects.create(
            wallet=wallet,
            transaction_type=WalletTransaction.CREDIT,
            amount=amount,
            reference=reference,
            description=description
        )

        # register the audit logs here
        AuditServices.log(
            user=wallet.user,
            action=AuditLog.Action.WALLET_CREDIT,
            description=f"wallet credited with {amount}",
            metadata={
                "amount":str(amount),
                "reference":reference,
                "wallet_balance":str(wallet.balance)
            }
        )

        return wallet