from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator,MinValueValidator

state_choices = (
    ('Andhra Pradesh', 'Andhra Pradesh'),
    ('Arunachal Pradesh', 'Arunachal Pradesh'),
    ('Assam', 'Assam'),
    ('Bihar', 'Bihar'),
    ('Chhattisgarh', 'Chhattisgarh'),
    ('Goa', 'Goa'),
    ('Gujarat', 'Gujarat'),
    ('Haryana', 'Haryana'),
    ('Himachal Pradesh', 'Himachal Pradesh'),
    ('Jharkhand', 'Jharkhand'),
    ('Karnataka', 'Karnataka'),
    ('Kerala', 'Kerala'),
    ('Madhya Pradesh', 'Madhya Pradesh'),
    ('Maharashtra', 'Maharashtra'),
    ('Manipur', 'Manipur'),
    ('Meghalaya', 'Meghalaya'),
    ('Mizoram', 'Mizoram'),
    ('Nagaland', 'Nagaland'),
    ('Odisha', 'Odisha'),
    ('Punjab', 'Punjab'),
    ('Rajasthan', 'Rajasthan'),
    ('Sikkim', 'Sikkim'),
    ('Tamil Nadu', 'Tamil Nadu'),
    ('Telangana', 'Telangana'),
    ('Tripura', 'Tripura'),
    ('Uttar Pradesh', 'Uttar Pradesh'),
    ('Uttarakhand', 'Uttarakhand'),
    ('West Bengal', 'West Bengal'),
)

class Customer(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    locality=models.CharField(max_length=100,default="")
    city=models.CharField(max_length=30)
    zip=models.IntegerField()
    state=models.CharField(choices=state_choices,max_length=50)

    def __str__(self):
        return str(self.id)
    
category_choice=(
    ('m','mobile'),
    ('l','laptop'),
    ('tw','topwear'),
    ('bw','bottomWear')
)

class Product(models.Model):
    title=models.CharField(max_length=100)
    selling_price=models.FloatField(default=0)
    discounted_price=models.FloatField(default=0)
    description=models.TextField()
    brand=models.CharField(max_length=50)
    category=models.CharField(choices=category_choice,max_length=2)
    product_image=models.ImageField(upload_to='product_images/')

    def __str__(self):
        return str(self.id)
    
class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)

    def __str__(self):
        return str(self.id)
    
    @property
    def totalcost(self):
        return self.quantity*self.product.discounted_price
    

status_choices=(
    ('pending','pending'),
    ('Accepted','Accepted'),
    ('Deliverd','Delivered'),
    ('Cancelled','Cancelled')
)

class OrderPlaced(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    order_Date=models.DateTimeField(auto_now_add=True)
    status_update=models.CharField(choices=status_choices,max_length=50,default='pending')

    @property
    def totalcost(self):
        return self.quantity*self.product.discounted_price
