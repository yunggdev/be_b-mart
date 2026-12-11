# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.contrib.auth.models import User
from django.db import models
from django.conf import settings


class Closing(models.Model):
    std = models.IntegerField()
    avc = models.FloatField()
    itm = models.IntegerField()
    inc = models.FloatField()
    hpp = models.FloatField()
    prf = models.FloatField()
    created_at = models.DateTimeField(db_column='created_at', auto_now_add= True)
    user = models.ForeignKey(User, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'closing'


class OrderDetail(models.Model):
    order = models.ForeignKey('Orders', models.DO_NOTHING, )
    product = models.ForeignKey('Product', models.DO_NOTHING, )
    quantity = models.IntegerField()
    price = models.FloatField(max_length=255)
    created_at = models.DateField(db_column='created_at', auto_now_add= True)
    user = models.ForeignKey(User, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'order_detail'


class Orders(models.Model):

    ORDER_TYPE = [
        ('offline', 'Offline'),
        ('online', 'Online'),
    ]

    invoice = models.CharField(max_length=50)
    total = models.IntegerField()
    voucher = models.FloatField(blank=True, null=True)
    discount = models.FloatField(blank=True, null=True)

    order_type = models.CharField(
        max_length=10,
        choices=ORDER_TYPE,
        default='offline'
    )

    # Kasir yang menangani transaksi POS
    cashier = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='cashier_orders',
        null=True,
        blank=True,
        db_column='user_id'
    )

    # Customer yang melakukan pemesanan
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='customer_orders',
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('On Process', 'On Process'),
            ('Need Pick-up', 'Need Pick-up'),
            ('Done', 'Done'),
        ],
        default='On Process'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = 'orders'



class Product(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    price = models.FloatField(blank=True, null=True)
    hpp = models.FloatField(blank=True, null=True)
    category = models.CharField(max_length=50, blank=True, null=True)
    stock = models.IntegerField(blank=True, null=True)
    user = models.ForeignKey(User, models.DO_NOTHING, blank=True, null=True)
    image = models.CharField(max_length=255, blank=True, null=True)
    def __str__(self):
        return f"name: {self.name} | Stock: {self.stock} | hpp: {self.hpp} | category: {self.category}| Price: {self.price}| img: {self.image} | user: {self.user}|"

    class Meta:
        managed = True
        db_table = 'product'
        
        
class Cart(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="carts")
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="cart_items")
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"],
                name="unique_user_product_cart"
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.product} - {self.quantity}"


# class User(models.Model):
#     username = models.CharField(max_length=100, blank=True, null=True)
#     email = models.CharField(max_length=100, blank=True, null=True)
#     password = models.CharField(max_length=100, blank=True, null=True)
#     kode_user = models.IntegerField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'user'
