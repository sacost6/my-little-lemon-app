from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from .views import MenuItemView, SingleMenuItemView


urlpatterns = [
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
    path('menu/items/', MenuItemView.as_view(), name='menu-items'),
    path('menu/items/<int:pk>/', SingleMenuItemView.as_view(), name='menu-item'),
]
