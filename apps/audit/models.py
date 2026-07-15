from django.db import models
from django.contrib.auth.models import User

class AuditLog(models.Model):
    class Action(models.TextChoices):
        REGISTER="REGISTER","Register"
        LOGIN="LOGIN","Login"
        EARN_POINTS = "EARN_POINTS", "Earn Points"
        REDEEM_POINTS = "REDEEM_POINTS", "Redeem Points"
        WALLET_CREDIT = "WALLET_CREDIT", "Wallet Credit"


    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="audit_logs")
    action = models.CharField(max_length=200, choices=Action.choices)
    description = models.TextField()
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table="audit_logs"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.action} - {self.user}"