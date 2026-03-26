from rest_framework.routers import DefaultRouter

from .views import UserViewSet, CheckoutViewSet, OrderViewSet, CartsViewSet, WishlistViewSet, TicketViewSet, OrderItemsViewSet, CartItemsViewSet, WishlistItemViewSet, CartsViewSet

router = DefaultRouter()
router.register(r"users", UserViewSet, basename="user")
router.register(r"checkout", CheckoutViewSet, basename="checkout")
router.register(r"orders", OrderViewSet, basename="order")
router.register(r"wishlists", WishlistViewSet, basename="wishlist")
router.register(r"tickets", TicketViewSet, basename="ticket")
router.register(r"order-items", OrderItemsViewSet, basename="orderitem")
router.register(r"cart-items", CartItemsViewSet, basename="cartitem")
router.register(r"wishlist-items", WishlistItemViewSet, basename="wishlistitem")
router.register(r"carts", CartsViewSet, basename="cart")
urlpatterns = router.urls
