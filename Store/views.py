from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Game, Cart, CartItem, Order, Review


# Список усіх ігор
class GameListView(ListView):
    model = Game
    template_name = 'store/game_list.html'
    context_object_name = 'games'


# Детальна інформація про гру
class GameDetailView(DetailView):
    model = Game
    template_name = 'store/game_detail.html'
    context_object_name = 'game'
    pk_url_kwarg = 'game_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reviews'] = Review.objects.filter(
            game=self.object
        )
        return context


# Кошик користувача
class CartView(LoginRequiredMixin, TemplateView):
    template_name = 'store/cart.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        cart, created = Cart.objects.get_or_create(
            user=self.request.user
        )

        items = CartItem.objects.filter(cart=cart)

        total = sum(
            item.game.price * item.quantity
            for item in items
        )

        context['cart'] = cart
        context['items'] = items
        context['total'] = total

        return context


# Додавання гри в кошик
class AddToCartView(LoginRequiredMixin, TemplateView):

    def get(self, request, *args, **kwargs):

        game = get_object_or_404(
            Game,
            id=self.kwargs['game_id']
        )

        cart, created = Cart.objects.get_or_create(
            user=request.user
        )

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            game=game
        )

        if not created:
            item.quantity += 1
            item.save()

        return redirect('cart')


# Створення замовлення
class CreateOrderView(LoginRequiredMixin, TemplateView):

    def get(self, request, *args, **kwargs):

        cart = get_object_or_404(
            Cart,
            user=request.user
        )

        items = CartItem.objects.filter(cart=cart)

        total = sum(
            item.game.price * item.quantity
            for item in items
        )

        Order.objects.create(
            user=request.user,
            total_price=total
        )

        items.delete()

        return redirect('game_list')


# Додавання відгуку
class AddReviewView(LoginRequiredMixin, TemplateView):

    def post(self, request, *args, **kwargs):

        game = get_object_or_404(
            Game,
            id=self.kwargs['game_id']
        )

        Review.objects.create(
            game=game,
            user=request.user,
            text=request.POST.get('text'),
            rating=request.POST.get('rating')
        )

        return redirect(
            'game_detail',
            game_id=game.id
        )