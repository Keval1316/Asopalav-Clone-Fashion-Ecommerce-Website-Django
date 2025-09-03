from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('categories/<int:category_id>/products', views.product_list, name='product_list'),
    path('products/<int:product_id>/',views.product_detail,name='product_detail'),

    # Authentication URLs
    path('signup/', views.user_signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    #cart urls
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/', views.view_cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('purchase-history/', views.purchase_history, name='purchase_history'),
    path('payment/<int:order_id>/', views.dummy_payment, name='dummy_payment'),

    # Wishlist URLs
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('wishlist/', views.view_wishlist, name='wishlist'),
    

     # Review URL
    path('products/<int:product_id>/add_review/', views.add_review, name='add_review'),
    
    # Profile URL
    path('profile/', views.profile, name='profile'),

    # path('order/status/<int:order_id>/', views.order_status, name='order_status'),
    
    # Admin Dashboard
    path('myadmin/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Order Management
    path('myadmin/order/update/<int:order_id>/', views.update_order_status, name='update_order_status'),

    # Category Management
    path('myadmin/add_category/', views.add_category, name='add_category'),
    path('myadmin/remove_category_list/', views.remove_category_list, name='remove_category_list'),
    path('myadmin/remove_category/<int:category_id>/', views.remove_category, name='remove_category'),

    # Product Management
    path('myadmin/add_product/', views.add_product, name='add_product'),
    path('myadmin/remove_product_list/', views.remove_product_list, name='remove_product_list'),
    path('myadmin/remove_product/<int:product_id>/', views.remove_product, name='remove_product'),

    # --- New URLs for Search & Home Service ---
    path('search/', views.product_search, name='product_search'),
    path('home-service/', views.home_service_request, name='home_service_request'),
    path('home-service/categories/', views.home_service_select_category, name='home_service_select_category'),
    path('home-service/categories/<int:category_id>/products/', views.home_service_products, name='home_service_products'),
    path('home-service/summary/', views.home_service_summary, name='home_service_summary'),
    path('home-service/remove-product/<int:product_id>/', views.home_service_remove_product, name='home_service_remove_product'),
    path('home-service/confirm/', views.home_service_confirm, name='home_service_confirm'),
    path('home-service/payment/<int:service_id>/', views.home_service_payment, name='home_service_payment'),
]