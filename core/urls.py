from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("api/token/",TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/register/", views.RegisterUserView.as_view(), name="register"),
    path("api/quotes/", views.QuoteListCreateView.as_view(), name="quote_list_create"),
    path("api/quotes/<int:pk>/", views.QuoteDetailView.as_view(), name="quote_detail"),
    path("api/quotes/random/", views.RandomQuoteView.as_view(), name="random_quote")
]
