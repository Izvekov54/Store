from django.contrib import admin
from .models import Game, Genre, Cart, CartItem, Review, Order

admin.site.register(Game)
admin.site.register(Genre)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Review)
admin.site.register(Order)