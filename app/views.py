from django.shortcuts import render,redirect
from . models import Cart,Product,Customer,OrderPlaced
from . forms import CustomerRegistrationForm,login_form,ChangePasswordForm,CustomerProfileForm
from django.contrib import messages
from django.views import View
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Q
def home(request):
 topwear=Product.objects.filter(category='tw')
 bottomwear=Product.objects.filter(category='bw')
 mobile=Product.objects.filter(category='m')

 return render(request, 'app/home.html',{'topwear':topwear,'bottomwear':bottomwear,'mobile':mobile})

def product_detail(request,pk):
 product=Product.objects.get(pk=pk)
 item_cart=False
 if request.user.is_authenticated:
    item_cart=Cart.objects.filter(Q(user=request.user) & Q(product=product)).exists()

 return render(request, 'app/productdetail.html',{'product':product,'item_cart':item_cart})
@login_required(login_url='/login/')
def add_to_cart(request):
 user=request.user
 product_id=request.GET.get('prod')
 product=Product.objects.get(id=product_id)
 Cart(user=user,product=product).save()
 return redirect('show_cart')

def show_cart(request):
  if request.user.is_authenticated:
    user=request.user
    carts=Cart.objects.filter(user=user)
    amount=0.0
    shipping=40
    for p in carts:
      value=p.quantity*p.product.discounted_price
      amount+=value
    totalamount=amount+shipping
    return render(request,'app/addtocart.html',{'carts':carts,'totalamt':totalamount,'amount':amount})
  
def pluscart(request):
  if request.method == 'GET':
    prod_id=request.GET['prod_id']
    c=Cart.objects.get(product=prod_id,user=request.user)
    c.quantity+=1
    c.save()
    cart_item=Cart.objects.filter(user=request.user)
    amount=0.0
    for p in cart_item:
      value=p.quantity*p.product.discounted_price
      amount+=value
    totalamount=amount+40

    data={
      'quantity':c.quantity,
      'amount':amount,
      'totalamount':totalamount
    }
    return JsonResponse(data)
  
def minuscart(request):
   if request.method == 'GET':
     prod_id=request.GET['prod_id']
     c=Cart.objects.get(product=prod_id,user=request.user)
     c.quantity-=1
     c.save()
     cart_items=Cart.objects.filter(user=request.user)
     amount=0.0
     for p in cart_items:
        value=p.quantity *p.product.discounted_price
        amount+=value
     totalamount=amount+40
     data={
       'quantity':c.quantity,
        'amount':amount,
        'totalamount':totalamount
     }
     return JsonResponse(data)
   
def removecart(request):
  if request.method == 'GET':
     prod_id=request.GET['prod_id']
     c=Cart.objects.get(product=prod_id,user=request.user)
     c.delete()
     cart_items=Cart.objects.filter(user=request.user)
     amount=0.0
     for p in cart_items:
        value=p.quantity*p.product.discounted_price
        amount+=value
     totalamount=amount+40 if amount >0 else 0
     data={
        'amount':amount,
        'totalamount':totalamount
     }
     return JsonResponse(data)

def buy_now(request):
 return render(request, 'app/buynow.html')

@login_required
def profile(request):
    if request.method == 'POST':
       form=CustomerProfileForm(request.POST)
       if form.is_valid():
          customer=form.save(commit=False)
          customer.user=request.user
          customer.save()
          messages.success(request,"profile is updated successfully")
          return redirect('profile')
       else:
         messages.error(request,"invalid data ")
    else:
      form=CustomerProfileForm()
    
    return render(request, 'app/profile.html',{'form':form})
@login_required
def address(request):
 add=Customer.objects.filter(user=request.user)
 return render(request, 'app/address.html',{'add':add})

def orders(request):
 user=request.user
 orders=OrderPlaced.objects.filter(user=user)
 return render(request, 'app/orders.html',{'order_placed':orders})

@login_required
def change_password(request):
    if request.method == 'POST':
       form=ChangePasswordForm(user=request.user,data=request.POST)
       if form.is_valid():
          user=form.save()
          update_session_auth_hash(request,user)
          messages.success(request,"your password changed successfully")
          return redirect('profile')
       else:
         messages.error(request,"please correct the error below")
    else:
      form=ChangePasswordForm(user=request.user)

    return render(request, 'app/changepassword.html',{'form':form})

def mobile(request,data=None):
  if data == None:
    mobiles=Product.objects.filter(category='m')
  elif data == "samsung" or data == "oppo" or data == "iphone":
    mobiles=Product.objects.filter(category='m').filter(brand=data)

  return render(request, 'app/mobile.html',{'mobiles':mobiles})

def login_view(request):
    if request.method == "POST":
      form=login_form(request,data=request.POST)
      if form.is_valid():
         username=form.cleaned_data.get('username')
         password=form.cleaned_data.get('password')
         user=authenticate(username=username,password=password)
         if user is not None:
            login(request,user)
            messages.success(request,"welcome to this website")
            return redirect('home')
         else:
           messages.error(request,"invalid credientals")
      else:
         messages.error(request,"your account is not created")
    else:
      form=login_form()

    return render(request, 'app/login.html',{'form':form})

def logout_view(req):
  logout(req)
  messages.success(req,"your account is logout successfully")
  return redirect('login')

class CustomerRegistrationView(View):
  def get(self,request):
    form=CustomerRegistrationForm()
    return render(request, 'app/customerregistration.html',{'form':form})
  def post(self,request):
      form=CustomerRegistrationForm(request.POST)
      if form.is_valid():
         form.save()
         messages.success(request,"your account succesfully created")

      return render(request, 'app/customerregistration.html',{'form':form})

def checkout(request):
   user=request.user
   address=Customer.objects.filter(user=user)
   cart_item=Cart.objects.filter(user=user)
   amount=0.0
   for p in cart_item:
     value=p.quantity*p.product.discounted_price
     amount+=value
   totalamount=amount+40
   return render(request, 'app/checkout.html',{'address':address,'totalamount':totalamount,'cart_item':cart_item})

def payment_done(request):
  user=request.user
  custid=request.GET.get('custid')
  customer=Customer.objects.get(id=custid)
  cart_items=Cart.objects.filter(user=user)
  for p in cart_items:
    OrderPlaced(user=user,customer=customer,product=p.product,quantity=p.quantity).save()
    p.delete()
  return redirect('orders')

def fashion(req):
  topwear=Product.objects.filter(category="tw")
  return render(req,"app/fashion.html",{'topwear':topwear})
def bottomfashion(req):
 bottomwear=Product.objects.filter(category='bw')
 return render(req,"app/bottomwear.html",{'bottomwear':bottomwear})

