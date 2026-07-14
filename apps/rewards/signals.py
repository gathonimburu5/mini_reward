from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import RewardAccount

@receiver(post_save, sender=User)
def create_reward_account(sender, instance, created, **kwargs):
    if created:
        RewardAccount.objects.create(user=instance)