from django.contrib import admin
from . models import *

@admin.register(Customer)
class customerModelAdmin(admin.ModelAdmin):
    list_display=['id','user','name','locality','city','zip','state']

@admin.register(Product)
class productModelAdmin(admin.ModelAdmin):
    list_display=['id','title','selling_price','discounted_price','description','brand','category','product_image']

@admin.register(Cart)
class cartModelAdmin(admin.ModelAdmin):
    list_display=['id','user','product','quantity']

@admin.register(OrderPlaced)
class orderModelAdmin(admin.ModelAdmin):
    list_display=['id','user','customer','product','quantity','order_Date','status_update']


