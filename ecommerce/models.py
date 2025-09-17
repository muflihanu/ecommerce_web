
from random import choices
from django.db import models
from django.utils import timezone


# Create your models here.
category_choice=(
    ('BR','biriyani'),
    ('TE','tea'),
    ('IC','icecream'),
    ('JC','juice'),
    ('CD','cooldrinks'),
    ('BG','burgger'),
    ('ML','meals'),   
)

city_list = [
    ("Kochi", "Kochi"),
    ("Thiruvananthapuram", "Thiruvananthapuram"),
    ("Kozhikode", "Kozhikode"),
    ("Thrissur", "Thrissur"),
    ("Kollam", "Kollam"),
    ("Alappuzha", "Alappuzha"),
    ("Palakkad", "Palakkad"),
    ("Malappuram", "Malappuram"),
    ("Kannur", "Kannur"),
    ("Kasaragod", "Kasaragod"),
    ("Pathanamthitta", "Pathanamthitta"),
    ("Idukki", "Idukki"),
    ("Wayanad", "Wayanad"),
]



state_list = [
    ("Andhra Pradesh", "Andhra Pradesh"),
    ("Arunachal Pradesh", "Arunachal Pradesh"),
    ("Assam", "Assam"),
    ("Bihar", "Bihar"),
    ("Chhattisgarh", "Chhattisgarh"),
    ("Goa", "Goa"),
    ("Gujarat", "Gujarat"),
    ("Haryana", "Haryana"),
    ("Himachal Pradesh", "Himachal Pradesh"),
    ("Jharkhand", "Jharkhand"),
    ("Karnataka", "Karnataka"),
    ("Kerala", "Kerala"),
    ("Madhya Pradesh", "Madhya Pradesh"),
    ("Maharashtra", "Maharashtra"),
    ("Manipur", "Manipur"),
    ("Meghalaya", "Meghalaya"),
    ("Mizoram", "Mizoram"),
    ("Nagaland", "Nagaland"),
    ("Odisha", "Odisha"),
    ("Punjab", "Punjab"),
    ("Rajasthan", "Rajasthan"),
    ("Sikkim", "Sikkim"),
    ("Tamil Nadu", "Tamil Nadu"),
    ("Telangana", "Telangana"),
    ("Tripura", "Tripura"),
    ("Uttar Pradesh", "Uttar Pradesh"),
    ("Uttarakhand", "Uttarakhand"),
    ("West Bengal", "West Bengal"),
    ("Andaman and Nicobar Islands", "Andaman and Nicobar Islands"),
    ("Chandigarh", "Chandigarh"),
    ("Dadra and Nagar Haveli and Daman and Diu", "Dadra and Nagar Haveli and Daman and Diu"),
    ("Delhi", "Delhi"),
    ("Jammu and Kashmir", "Jammu and Kashmir"),
    ("Ladakh", "Ladakh"),
    ("Lakshadweep", "Lakshadweep"),
    ("Puducherry", "Puducherry"),
]


class Product(models.Model):
    title=models.CharField(max_length=100)
    selling_price=models.FloatField()
    discounted_price=models.FloatField()
    description=models.TextField()
    composition=models.TextField(default="")
    category=models.CharField(choices=category_choice,max_length=2)
    product_image=models.ImageField(upload_to="productss")

    def __str__(self):
        return self.title


class UserRegistration(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    phone=models.CharField(max_length=15)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class Profile(models.Model):
    user=models.OneToOneField(UserRegistration,on_delete=models.CASCADE)
    image=models.ImageField(default="profile_pic/default.png",upload_to="profile_pic")



class Address_class(models.Model):
    user = models.ForeignKey(UserRegistration, on_delete=models.CASCADE, null=True, blank=True)

    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=13)
    locality=models.CharField(max_length=200)
    city=models.CharField(max_length=100, choices=city_list)
    state=models.CharField(max_length=100, choices=state_list)
    pincode=models.IntegerField()
    
    def __str__(self):
        return f"{self.name} - {self.city}, {self.state} ({self.pincode})"


class Cart_item(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    user=models.ForeignKey(UserRegistration,on_delete=models.CASCADE)
    added_date=models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return self.quantity * self.product.discounted_price  # assuming discounted_price is in Product model

    def __str__(self):
        return f"{self.quantity} × {self.product.title}"   

class Order_confirm(models.Model):

    order_status=[
        ('pending','pending'),
        ('processing','processing'),
        ('shipped','shipped'),
        ('delivered','delivered'),
        ('cancelled','cancelled'),
    ]
    user = models.ForeignKey(UserRegistration, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    address = models.ForeignKey(Address_class, on_delete=models.CASCADE, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.FloatField()
    added_date = models.DateTimeField(default=timezone.now)
    is_paid = models.BooleanField(default=False)
    status=models.CharField(max_length=20,choices=order_status ,default='pending')

    def __str__(self):
        return f"Order {self.id} - {self.user.username} - {self.product.title}-{self.status}"
