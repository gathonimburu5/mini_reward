from django.urls import path
from .views import (EarnPointsView, RedeemPointView, RewardBalanceView, RewardHistoryView)

urlpatterns = [
    path("earn/", EarnPointsView.as_view(), name="earn-points"),
    path("redeem/", RedeemPointView.as_view(), name="redeem-points"),
    path("balance/", RewardBalanceView.as_view(), name="reward-balance"),
    path("history/", RewardHistoryView.as_view(), name="reward-history"),
]