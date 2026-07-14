from decimal import Decimal
from apps.wallet.models import Wallet, WalletTransaction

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

        return wallet