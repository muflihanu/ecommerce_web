
from django.urls import path
from .import views as v

urlpatterns = [
    path('',v.home, name='home'),
    path('category/<str:val>/', v.category, name='category'),
    path('product_details/<int:pk>/',v.product_details, name='product_details'),
    path('about/',v.about,name="about"),
    path('contact/',v.contact,name="contact"),
    path('register/',v.userregistration,name="userregistration"),
    path('login/',v.userlogin, name="userlogin"),
    path('logout/',v.userlogout, name="userlogout"),
    path('email_change/',v.email_change,name="email_change"),
    path('profile/',v.profile_fun,name="profile_fun"),
    path('address/',v.address_fun,name="address_fun"),
    path('updateaddress/<int:pk>/',v.updateaddress,name="updateaddress"),
    path('add/<int:product_id>/', v.Add_to_cart, name='add_to_cart'),
    path('cart/', v.view_cart, name='view_cart'),
    path('cart/increase/<int:item_id>/', v.increase_quantity, name='increase_quantity'),
    path('cart/decrease/<int:item_id>/', v.decrease_quantity, name='decrease_quantity'),
    path('cart/remove/<int:item_id>/', v.remove_from_cart, name='remove_from_cart'),
    path('place_order/',v.place_order,name="place_order"),
    path('confirm_order/<int:product_id>/<int:address_id>/', v.confirm_order, name='confirm_order'),
    path('pyment/',v.pyment ,name="pyment"),
    path('track_order/',v.track_order ,name="track_order"),

    

]