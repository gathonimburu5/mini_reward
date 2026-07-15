from django.db import models

class RewardSettings(models.Model):
    points_per_currency = models.PositiveIntegerField(default=10)

    class Meta:
        db_table="reward_settings"
        verbose_name = "Reward Setting"
        verbose_name_plural = "Reward Settings"

    def __str__(self):
        return f"1 currency = {self.points_per_currency} points"