from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.conf import settings
from rest_framework import status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
import stripe

from .models import Checkout, Order, OrderItem, Ticket, CartItems, Carts, Wishlist, WishlistItem,CartItems
from .serializers import (
	UserSerializer,
	TicketSerializer,
	CartItemsSerializer,
	CartsSerializer,
	WishlistSerializer,
	WishlistItemSerializer,
	CheckoutSerializer,
	OrderSerializer,
	OrderItemSerializer,
)

stripe.api_key = settings.STRIPE_SECRET_KEY


class UserViewSet(viewsets.ModelViewSet):
	queryset = User.objects.all()
	serializer_class = UserSerializer

	def get_permissions(self):
		if self.action in ["create", "login"]:
			return [AllowAny()]
		return [IsAuthenticated()]

	def create(self, request, *args, **kwargs):
		"""Register new user and return token"""
		serializer = self.get_serializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		user = serializer.save()
		# Force token creation (signal creates it automatically, but get_or_create ensures it exists)
		token, _ = Token.objects.get_or_create(user=user)
		return Response(
			{"token": token.key, "user": UserSerializer(user).data},
			status=status.HTTP_201_CREATED,
		)

	@action(methods=["post"], detail=False)
	def login(self, request):
		"""Login and return token"""
		username = request.data.get("username")
		password = request.data.get("password")

		if not username or not password:
			return Response(
				{"detail": "Username and password required."},
				status=status.HTTP_400_BAD_REQUEST,
			)

		user = authenticate(request=request, username=username, password=password)
		if user is None:
			return Response(
				{"detail": "Invalid credentials."},
				status=status.HTTP_400_BAD_REQUEST,
			)

		token, _ = Token.objects.get_or_create(user=user)
		return Response({"token": token.key, "user": UserSerializer(user).data})

	@action(methods=["post"], detail=False)
	def logout(self, request):
		"""Logout by deleting token"""
		Token.objects.filter(user=request.user).delete()
		return Response(status=status.HTTP_204_NO_CONTENT)


class CheckoutViewSet(viewsets.ModelViewSet):
	queryset = Checkout.objects.all()
	serializer_class = CheckoutSerializer
	permission_classes = [IsAuthenticated]

	def create(self, request, *args, **kwargs):
		"""Process checkout with credit card payment or cash"""
		payment_method = request.data.get("payment_method", "").lower()
		items = request.data.get("items", [])
		
		# Validate payment method (accept both 'credit_card' and 'stripe' for compatibility)
		if payment_method not in ["credit_card", "stripe", "cash"]:
			return Response(
				{"detail": "Invalid payment method. Choose 'credit_card' or 'cash'."},
				status=status.HTTP_400_BAD_REQUEST,
			)
		
		# Normalize payment method for storage
		if payment_method == "stripe":
			payment_method = "credit_card"
		
		# Validate items
		if not items:
			return Response(
				{"detail": "No items in cart"},
				status=status.HTTP_400_BAD_REQUEST,
			)
		
		total_price = request.data.get("total_price")
		if not total_price:
			return Response(
				{"detail": "total_price is required"},
				status=status.HTTP_400_BAD_REQUEST,
			)
		
		# For Credit Card payment
		if payment_method == "credit_card":
			# For now, accept test cards without real payment processing
			# In production, you'd integrate with a real payment gateway
			payment_status = "paid"
			payment_id = f"cc_{request.user.id}_{int(float(total_price)*100)}"
		else:
			# Cash payment
			payment_status = "pending"
			payment_id = None
		
		# Create a temporary cart for the checkout
		first_item = items[0]
		ticket = Ticket.objects.get(id=first_item["ticket"])
		cart = Carts.objects.create(
			user=request.user,
			ticket=ticket,
			quantity=first_item.get("quantity", 1),
			price=total_price
		)
		
		# Create checkout
		checkout = Checkout.objects.create(
			user=request.user,
			cart=cart,
			FirstName=request.data.get("FirstName", ""),
			LastName=request.data.get("LastName", ""),
			Address=request.data.get("Address", ""),
			City=request.data.get("City", ""),
			PhoneNumber=request.data.get("PhoneNumber", ""),
			payment_method=payment_method,
			total_price=total_price,
		)
		
		# Create order
		order = Order.objects.create(
			user=request.user,
			checkout=checkout,
			FirstName=request.data.get("FirstName", ""),
			LastName=request.data.get("LastName", ""),
			Address=request.data.get("Address", ""),
			City=request.data.get("City", ""),
			PhoneNumber=request.data.get("PhoneNumber", ""),
			payment_method=payment_method,
			total_price=total_price,
		)
		
		# Create order items
		for item in items:
			ticket = Ticket.objects.get(id=item["ticket"])
			OrderItem.objects.create(
				order=order,
				ticket=ticket,
				quantity=item.get("quantity", 1),
				price=ticket.price * item.get("quantity", 1)
			)
		
		response_data = {
			"checkout": CheckoutSerializer(checkout).data,
			"order_id": order.id,
			"payment_status": payment_status,
			"message": f"Checkout successful. Payment method: {payment_method}",
		}
		
		if payment_id:
			response_data["payment_id"] = payment_id
		
		return Response(response_data, status=status.HTTP_201_CREATED)
	
	def get_queryset(self):
		"""Users can only see their own checkouts"""
		return Checkout.objects.filter(user=self.request.user)
	
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        """Users can only see their own orders"""
        return Order.objects.filter(user=self.request.user)

class CartItemsViewSet(viewsets.ModelViewSet):
    queryset = CartItems.objects.all()
    serializer_class = CartItemsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Users can only see their own cart items"""
        return CartItems.objects.filter(cart__user=self.request.user)
class CartsViewSet(viewsets.ModelViewSet):
    queryset = Carts.objects.all()
    serializer_class = CartsSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        """Users can only see their own carts"""
        return Carts.objects.filter(user=self.request.user)
class WishlistViewSet(viewsets.ModelViewSet):
    queryset = Wishlist.objects.all()
    serializer_class = WishlistSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        """Users can only see their own wishlists"""
        return Wishlist.objects.filter(user=self.request.user)
class WishlistItemViewSet(viewsets.ModelViewSet):
    queryset = WishlistItem.objects.all()
    serializer_class = WishlistItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Users can only see their own wishlist items"""
        return WishlistItem.objects.filter(wishlist__user=self.request.user)
class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer


    def get_queryset(self):
        """Users can see all tickets"""
        return Ticket.objects.all()
	

class OrderItemsViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

    def get_queryset(self):
        """Users can only see their own order items"""
        return OrderItem.objects.filter(order__user=self.request.user)  
