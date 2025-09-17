from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from .forms import EmailChangeForm, Profileform, Userregisterform, addressform, userloginform
from django.shortcuts import get_object_or_404
from .models import *


# Create your views here.
def home(request):
    product = Product.objects.all()
   
    return render(request, 'home.html', {'product': product})

def about(request):
    return render(request, "about.html")    

def contact(request):
    return render(request, "contact.html")     

def category(request, val):
    product = Product.objects.filter(category=val)
    return render(request, "category.html", {
        'product': product,
    })

def product_details(request, pk):
    product = Product.objects.filter(id=pk).first()
    return render(request, 'prodect_details.html', {'product': product})

def userregistration(request):
    if request.method == 'POST':
        form = Userregisterform(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.password = make_password(form.cleaned_data['password'])
            data.save()
            messages.success(request, "Your registration was completed successfully!")
            return redirect('userlogin')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = Userregisterform()
    
    return render(request, 'userregistration.html', {'form': form})    

def userlogin(request):
    if request.method == 'POST':
        form= userloginform(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            try:
                user = UserRegistration.objects.get(username=username)
                if check_password(password, user.password):
                    request.session['username'] = username
                    request.session['user_id'] = user.id
                    messages.success(request, f"Welcome back, {username}!")
                    return redirect('home')
                else:
                    messages.error(request, 'Invalid username or password')
            except UserRegistration.DoesNotExist:
                messages.error(request, 'Invalid username or password')
    else:
        form = userloginform()

    return render(request, "userlogin.html", {'form': form})
                         

def userlogout(request):
    # Clear session data
    if 'username' in request.session:
        del request.session['username']
    if 'user_id' in request.session:
        del request.session['user_id']
    
    messages.success(request, "You have been logged out successfully!")
    return redirect('home')    





def email_change(request):

    if 'user_id' not in request.session:
            messages.error(request,"user not found!")
            return redirect('userlogin')
    user=UserRegistration.objects.get(id=request.session['user_id'])
    if request.method == 'POST':
        
        form=EmailChangeForm(request.POST,instance=user)

        if form.is_valid():
            form.save()
            messages.success(request,"email changed successfully...")
            return redirect('home')
            
        else:
            messages.error("invalid email")
            return redirect('email_change')

    else:
        form=EmailChangeForm(instance=user)   
    return render(request,"updatelogin.html",{'form':form})             
    
        

def profile_fun(request):
    # Ensure user is logged in using session-based auth
    if 'user_id' not in request.session:
        messages.error(request, "Please log in to view your profile.")
        return redirect('userlogin')
   
    user = UserRegistration.objects.get(id=request.session['user_id'])
    address = Address_class.objects.filter(user=user).first()  # Returns one object or None

    profile, _ = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        form = Profileform(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('profile')
    else:
        form = Profileform(instance=profile)

    return render(request, "profile.html", {"form": form, "profile": profile ,'address':address})                
            

def address_fun(request):
    if 'user_id' not in request.session:
        messages.error(request, "Please log in to add an address.")
        return redirect('userlogin')

    user = UserRegistration.objects.get(id=request.session['user_id'])
    if request.method == 'POST':
        form=addressform(request.POST)
        if form.is_valid():
            data= form.save(commit=False)
            data.user=user
            data.save()

            return redirect("profile_fun")
    else:
        if 'user_id' not in request.session:
            messages.error(request, "Please log in to view your Address.")
            return redirect('userlogin')

        form=addressform()
    return render(request,"address.html",{'form':form})      

def updateaddress(request,pk):
    user = UserRegistration.objects.get(id=request.session['user_id'])
    data = get_object_or_404(Address_class, pk=pk,user=user)
    if request.method =='POST':
        form=addressform(request.POST,instance=data)
        if form.is_valid():
            form.save()
            
            return redirect('profile_fun')

    else:
        form=addressform(instance=data)
    return render(request,"updateaddress.html",{'form':form})            


def Add_to_cart(request,product_id):
    if 'user_id'  not in request.session:
        messages.error(request,"please login")
        return redirect('userlogin')
    user = get_object_or_404(UserRegistration, id=request.session.get('user_id'))
    product = get_object_or_404(Product, id=product_id)
    item, created = Cart_item.objects.get_or_create(
        product=product,
        user=user,
        defaults={'quantity': 1}  # start with 1
    )
    if not created:
        item.quantity += 1
        item.save()
    return redirect('view_cart')

       
def view_cart(request):
     if 'user_id' not in request.session:
         messages.error(request, "please login")
         return redirect('userlogin')
     user = get_object_or_404(UserRegistration, id=request.session.get('user_id'))
     cart_items = Cart_item.objects.filter(user=user)
     total = sum(item.quantity * item.product.discounted_price for item in cart_items)
     return render(request, "view_cart.html", {'cart_items': cart_items, 'total': total})


def increase_quantity(request, item_id):
     if 'user_id' not in request.session:
         messages.error(request, "please login")
         return redirect('userlogin')
     user = get_object_or_404(UserRegistration, id=request.session.get('user_id'))
     item = get_object_or_404(Cart_item, id=item_id, user=user)
     item.quantity += 1
     item.save()
     return redirect('view_cart')


def decrease_quantity(request, item_id):
     if 'user_id' not in request.session:
         messages.error(request, "please login")
         return redirect('userlogin')
     user = get_object_or_404(UserRegistration, id=request.session.get('user_id'))
     item = get_object_or_404(Cart_item, id=item_id, user=user)
     if item.quantity > 1:
         item.quantity -= 1
         item.save()
     else:
         item.quantity=1
     return redirect('view_cart')


def remove_from_cart(request, item_id):
     if 'user_id' not in request.session:
         messages.error(request, "please login")
         return redirect('userlogin')
     user = get_object_or_404(UserRegistration, id=request.session.get('user_id'))
     item = get_object_or_404(Cart_item, id=item_id, user=user)
     item.delete()
     return redirect('view_cart')


def place_order(request):
    user=request.session.get('user_id')     
    obj=Address_class.objects.filter(user=user)
    pro=Cart_item.objects.filter(user=user)
    total=sum(item.quantity*item.product.discounted_price for item in pro)
    return render(request,"place_order.html",{'obj':obj,'pro':pro,'total':total})    


def confirm_order(request,product_id,address_id):
    if 'user_id' not in request.session:
        messages.error(request, "please login")
        return redirect('userlogin')
     
    user_id = request.session.get('user_id')    
    user = UserRegistration.objects.get(id=user_id)   # ✅ use get instead of filter
    product = Product.objects.get(id=product_id)      # ✅ product doesn’t have user field
    address = Address_class.objects.get(id=address_id, user=user) 
    try:
        items = Cart_item.objects.get(user=user,product=product_id)

    except:    
    
         messages.error(request, "Your cart is empty.")
         return redirect('view_cart')
  
    
  
 
    Order_confirm.objects.create(
            user=user,
            product=product,
            address=address,
            quantity=items.quantity,
            total_price=items.total_price()   
        )
    items.delete()
    messages.success(request, "Order confirmed successfully!")
    return redirect('pyment')


def pyment(request):
    return render(request,"pyment.html")    



def track_order(request):
   
    user=request.session.get('user_id')
    order=Order_confirm.objects.filter(user=user)

    return render(request,"track_order.html",{'order':order})    
