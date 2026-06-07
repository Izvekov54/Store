from django.urls import path
from django.contrib import admin
from Store.views import (
    GameListView,
    GameDetailView,
    CartView,
    AddToCartView,
    CreateOrderView,
    AddReviewView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path(
        '',
        GameListView.as_view(),
        name='game_list'
    ),

    path(
        'game/<int:game_id>/',
        GameDetailView.as_view(),
        name='game_detail'
    ),

    path(
        'cart/',
        CartView.as_view(),
        name='cart'
    ),

    path(
        'add-to-cart/<int:game_id>/',
        AddToCartView.as_view(),
        name='add_to_cart'
    ),

    path(
        'create-order/',
        CreateOrderView.as_view(),
        name='create_order'
    ),

    path(
        'add-review/<int:game_id>/',
        AddReviewView.as_view(),
        name='add_review'
    ),
]