from django.contrib.auth.models import User
from rest_framework import serializers

from .models import (
	CartItems,
	Carts,
	Checkout,
	Order,
	OrderItem,
	Ticket,
	Wishlist,
	WishlistItem,
)


class UserSerializer(serializers.ModelSerializer):
	password = serializers.CharField(write_only=True, required=False, style={"input_type": "password"})

	class Meta:
		model = User
		fields = ["id", "username", "email", "password", "first_name", "last_name"]
		extra_kwargs = {
			"password": {"write_only": True, "required": False}
		}

	def create(self, validated_data):
		# create_user() hashes the password automatically
		return User.objects.create_user(
			username=validated_data["username"],
			email=validated_data.get("email", ""),
			password=validated_data["password"],
			first_name=validated_data.get("first_name", ""),
			last_name=validated_data.get("last_name", ""),
		)

	def update(self, instance, validated_data):
		password = validated_data.pop("password", None)
		for attr, value in validated_data.items():
			setattr(instance, attr, value)
		if password:
			instance.set_password(password)
		instance.save()
		return instance


class TicketSerializer(serializers.ModelSerializer):
	image = serializers.SerializerMethodField()

	class Meta:
		model = Ticket
		fields = ["id", "title", "image", "description", "price", "available"]

	def get_image(self, obj):
		if obj.image:
			request = self.context.get('request')
			if request:
				return request.build_absolute_uri(obj.image.url)
			return obj.image.url
		return None


class CartItemsSerializer(serializers.ModelSerializer):
	ticket_detail = TicketSerializer(source="ticket", read_only=True)

	class Meta:
		model = CartItems
		fields = ["id", "cart", "ticket", "ticket_detail", "quantity"]


class CartsSerializer(serializers.ModelSerializer):
	user_detail = UserSerializer(source="user", read_only=True)
	items = CartItemsSerializer(many=True, read_only=True)
	ticket_detail = TicketSerializer(source="ticket", read_only=True)

	class Meta:
		model = Carts
		fields = ["id", "user", "user_detail", "ticket", "ticket_detail", "quantity", "price", "items"]
		extra_kwargs = {"user": {"read_only": True}}


class CheckoutSerializer(serializers.ModelSerializer):
	user_detail = UserSerializer(source="user", read_only=True)
	cart_detail = CartsSerializer(source="cart", read_only=True)

	class Meta:
		model = Checkout
		fields = [
			"id",
			"user",
			"user_detail",
			"cart",
			"cart_detail",
			"FirstName",
			"LastName",
			"Address",
			"City",
			"PhoneNumber",
			"payment_method",
			"total_price",
			"created_at",
		]
		extra_kwargs = {"user": {"read_only": True}}


class OrderItemSerializer(serializers.ModelSerializer):
	ticket_detail = TicketSerializer(source="ticket", read_only=True)

	class Meta:
		model = OrderItem
		fields = ["id", "order", "ticket", "ticket_detail", "quantity", "price"]


class OrderSerializer(serializers.ModelSerializer):
	user_detail = UserSerializer(source="user", read_only=True)
	checkout_detail = CheckoutSerializer(source="checkout", read_only=True)
	items = serializers.SerializerMethodField()

	class Meta:
		model = Order
		fields = [
			"id",
			"user",
			"user_detail",
			"checkout",
			"checkout_detail",
			"FirstName",
			"LastName",
			"Address",
			"City",
			"PhoneNumber",
			"payment_method",
			"total_price",
			"created_at",
			"tickets",
			"items",
		]
		extra_kwargs = {"user": {"read_only": True}}

	def get_items(self, obj):
		qs = OrderItem.objects.filter(order=obj).select_related("ticket")
		return OrderItemSerializer(qs, many=True).data


class WishlistItemSerializer(serializers.ModelSerializer):
	ticket_detail = TicketSerializer(source="ticket", read_only=True)

	class Meta:
		model = WishlistItem
		fields = ["id", "wishlist", "ticket", "ticket_detail"]


class WishlistSerializer(serializers.ModelSerializer):
	user_detail = UserSerializer(source="user", read_only=True)
	tickets_detail = TicketSerializer(source="tickets", many=True, read_only=True)
	items = WishlistItemSerializer(many=True, read_only=True)

	class Meta:
		model = Wishlist
		fields = ["id", "user", "user_detail", "tickets", "tickets_detail", "items"]
		extra_kwargs = {"user": {"read_only": True}}

