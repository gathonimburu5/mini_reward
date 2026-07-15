from django.urls import path
from .views import (WalletBalanceView, WalletHistoryView)

urlpatterns = [
    path("balance/", WalletBalanceView.as_view()),
    path("history/", WalletHistoryView.as_view()),
]