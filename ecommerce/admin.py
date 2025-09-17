from django.contrib import admin
from .models import *

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=('title','selling_price','discounted_price', 'category','product_image')


admin.site.register(UserRegistration)  
admin.site.register(Address_class)
admin.site.register(Profile)
admin.site.register(Cart_item)
admin.site.register(Order_confirm)




# Register your models here.
