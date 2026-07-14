from django.db import models
from django.contrib.auth.models import User


class RewardAccount(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="reward_account")
    available_points = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table="reward_account"

    def __str__(self):
        return f"{self.user.username} Rewards"

class RewardTransactions(models.Model):
    EARN = "EARN"
    REDEEM = "REDEEM"
    TRANSACTION_TYPE_CHOICE = [('EARN', 'earn'), ('REDEEM','redeem')]

    reward_account = models.ForeignKey(RewardAccount, on_delete=models.CASCADE, related_name="reward_transactions")
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE_CHOICE)
    points = models.IntegerField()
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table="reward_transactions"
        ordering=["-created_at"]

    def __str__(self):
        return f"{self.transaction_type} ({self.points})"
