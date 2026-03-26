from django.contrib import admin
from .models import Ticket,Carts,CartItems,Checkout,Order,OrderItem,Wishlist,WishlistItem
# Register your models here.

admin.site.register(Ticket)
admin.site.register(Carts)
admin.site.register(CartItems)
admin.site.register(Checkout)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Wishlist)
admin.site.register(WishlistItem)
