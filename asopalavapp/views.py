from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import SignUpForm
from django.http import JsonResponse
from django.urls import reverse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from .forms import PaymentForm, CategoryForm, ProductForm, HomeServiceRequestForm, HomeServiceDateForm
import random

# --- User Authentication ---
def user_signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Signup successful!")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'asopalavapp/signup.html', {'form': form})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Login successful!")
            # Redirect back to the page the user was on or to home.
            return redirect(request.GET.get('next') or 'home')
    else:
        form = AuthenticationForm()
    return render(request, 'asopalavapp/login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

def home(request):
    # If staff, make Admin Dashboard the landing page
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')
    categories=Category.objects.exclude(name__in=['BRIDAL','GROOM'])
    wedding_coutures=Category.objects.filter(name__in=['BRIDAL','GROOM'])
    stores = Store.objects.all()
    
    context = {'categories': categories, 'wedding_coutures': wedding_coutures, 'stores': stores,'user': request.user}
    return render(request, 'asopalavapp/home.html', context)

def product_list(request,category_id):    
    category = get_object_or_404(Category,id=category_id)
    products = Product.objects.filter(category=category)
    return render(request, 'asopalavapp/product_list.html', {'products': products, 'category': category})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    images = ProductImage.objects.filter(product=product)
    reviews = Review.objects.filter(product=product).order_by('-created_at')
    avg_rating = product.average_rating()
    similar_products = Product.objects.filter(category=product.category).exclude(id=product.id)
    context = {
        'product': product,
        'images': images,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'similar_products': similar_products
    }
    return render(request, 'asopalavapp/product_detail.html', context)

# --- Cart Functionality ---
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        size = request.POST.get('size')
        if not size:
            messages.error(request, "Please select a size before adding to the cart.")
            return redirect('product_detail', product_id=product.id)
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product, size=size)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        messages.success(request, f"{product.name} (Size: {size}) added to your cart.")
        return redirect('cart')
    else:
        return redirect('product_detail', product_id=product.id)


@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('cart')

@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    total = sum(item.product.price * item.quantity for item in items)
    context = {'items': items, 'total': total}
    return render(request, 'asopalavapp/cart.html', context)

# ------------------------------
# Wishlist Functionality
# ------------------------------
@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    # Check if already in wishlist
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if created:
        messages.success(request, f"Added {product.name} to your wishlist.")
    else:
        messages.info(request, f"{product.name} is already in your wishlist.")
    # Redirect back to product detail page or previous page
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def remove_from_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_item = Wishlist.objects.filter(user=request.user, product=product)
    if wishlist_item.exists():
        wishlist_item.delete()
        messages.success(request, f"Removed {product.name} from your wishlist.")
    return redirect('wishlist')

@login_required
def view_wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user)
    context = {'wishlist_items': wishlist_items}
    return render(request, 'asopalavapp/wishlist.html', context)

# ------------------------------
# Review Functionality
# ------------------------------
@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        rating = int(request.POST.get('rating', 0))
        comment = request.POST.get('comment', '')
        # Create review – you might also want to check if the user has already reviewed
        Review.objects.create(user=request.user, product=product, rating=rating, comment=comment)
        messages.success(request, "Thank you for your review!")
        return redirect('product_detail', product_id=product.id)
    return redirect('product_detail', product_id=product.id)

@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)
    items = cart.items.all()
    if not items:
         return redirect('cart')
    total = sum(item.product.price * item.quantity for item in items)
    if request.method == 'POST':
         # Create an order from the cart items
         order = Order.objects.create(user=request.user, total_price=total)
         for item in items:
              OrderItem.objects.create(
                  order=order,
                  product=item.product,
                  quantity=item.quantity,
                  price=item.product.price
              )
         cart.items.all().delete()  # Empty the cart after order creation
         return redirect('dummy_payment', order_id=order.id)
    context = {'items': items, 'total': total}
    return render(request, 'asopalavapp/checkout.html', context)


@login_required
def dummy_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            # Simulate processing payment with the provided info
            order.status = 'processing'
            order.save()
            messages.success(request, "Payment successful, your order is being processed.")
            return redirect('purchase_history')
    else:
        form = PaymentForm()
    return render(request, 'asopalavapp/dummy_payment.html', {'order': order, 'form': form})

@login_required
def purchase_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'asopalavapp/purchase_history.html', {'orders': orders})
# ------------------------------
# Profile Page
# ------------------------------
@login_required
def profile(request):
    # Fetch user-related data such as orders and wishlist
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    wishlist_items = Wishlist.objects.filter(user=request.user)
    context = {
        'orders': orders,
        'wishlist_items': wishlist_items,
    }
    return render(request, 'asopalavapp/profile.html', context)

@staff_member_required
def admin_dashboard(request):
    orders = Order.objects.all().order_by('-created_at')
    categories = Category.objects.all()  # get all main categories
    products = Product.objects.all()       # get all products
    context = {
        'orders': orders,
        'categories': categories,
        'products': products,
    }
    return render(request, 'asopalavapp/admin_dashboard.html', context)

@login_required
def update_order_status(request, order_id):
    """
    Update the status of an order.
    Only superusers (admins) are allowed.
    """
    if not request.user.is_superuser:
        messages.error(request, "Access denied.")
        return redirect('home')
    order = get_object_or_404(Order, id=order_id)
    if request.method == "POST":
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES).keys():
            order.status = new_status
            order.save()
            messages.success(request, f"Order #{order.id} status updated to {new_status}.")
    return redirect('admin_dashboard')

@staff_member_required
def add_category(request):
    """
    Admin view to add a new main category.
    """
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Category added successfully.")
            return redirect('admin_dashboard')
    else:
        form = CategoryForm()
    return render(request, 'asopalavapp/add_category.html', {'form': form})

@staff_member_required
def add_product(request):
    """
    Admin view to add a new product.
    If the product belongs to an existing category, set its details.
    Otherwise, the admin should add a new category first.
    Supports adding multiple product images.
    """
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            # Process additional images if provided
            if request.FILES.getlist('images'):
                for img in request.FILES.getlist('images'):
                    ProductImage.objects.create(product=product, image=img)
            messages.success(request, "Product added successfully.")
            return redirect('admin_dashboard')
    else:
        form = ProductForm()
    return render(request, 'asopalavapp/add_product.html', {'form': form})

@staff_member_required
def remove_category_list(request):
    """
    Page displaying all categories, allowing admin to remove them.
    """
    categories = Category.objects.all()
    return render(request, 'asopalavapp/remove_category_list.html', {'categories': categories})

@staff_member_required
def remove_product_list(request):
    """
    Page displaying all products, allowing admin to remove them.
    """
    products = Product.objects.all()
    return render(request, 'asopalavapp/remove_product_list.html', {'products': products})

@staff_member_required
def remove_category(request, category_id):
    """
    Admin view to confirm and remove a category.
    """
    category = get_object_or_404(Category, id=category_id)

    if request.method == "POST":
        category.delete()
        messages.success(request, "Category removed successfully.")
        return redirect('remove_category_list')

    return render(request, 'asopalavapp/confirm_delete.html', {
        'object': category, 
        'type': 'category', 
        'delete_url': 'remove_category'
    })

@staff_member_required
def remove_product(request, product_id):
    """
    Admin view to confirm and remove a product.
    """
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        product.delete()
        messages.success(request, "Product removed successfully.")
        return redirect('remove_product_list')

    return render(request, 'asopalavapp/confirm_delete.html', {
        'object': product, 
        'type': 'product', 
        'delete_url': 'remove_product'
    })


# ----- Search Functionality -----
def product_search(request):
    """
    Returns JSON suggestions of products matching the query parameter 'q'
    """
    query = request.GET.get('q', '')
    suggestions = []
    if query:
        products = Product.objects.filter(name__icontains=query)[:5]
        for product in products:
            suggestions.append({
                'id': product.id,
                'name': product.name,
                'url': reverse('product_detail', args=[product.id])
            })
    return JsonResponse({'suggestions': suggestions})

# ----- Home Service Functionality -----

def home_service_request(request):
    """
    Step 1: Display form for user to input name, address and phone.
    Save the data in session and then redirect to product selection.
    """
    if request.method == 'POST':
        form = HomeServiceRequestForm(request.POST)
        if form.is_valid():
            # Save data in session
            request.session['hs_info'] = form.cleaned_data
            # Initialize selected products list
            request.session['hs_selected_products'] = []
            return redirect('home_service_select_category')
    else:
        form = HomeServiceRequestForm()
    return render(request, 'asopalavapp/home_service_request.html', {'form': form})

def home_service_select_category(request):
    """
    Step 2: Show all categories so the user can choose one for product selection.
    """
    categories = Category.objects.all()
    return render(request, 'asopalavapp/home_service_categories.html', {'categories': categories})

def home_service_products(request, category_id):
    """
    Step 3: List all products for the given category.
    Each product card shows a checkbox for selection.
    Limit selection to a maximum of 12 (JavaScript on the template will enforce the limit).
    """
    category = Category.objects.get(id=category_id)
    products = Product.objects.filter(category=category)
    if request.method == 'POST':
        # Get list of selected product IDs (as strings)
        selected = request.POST.getlist('selected_products')
        # Save/update selected products in session (ensure uniqueness)
        current = request.session.get('hs_selected_products', [])
        # Append new ones ensuring no duplicates and maximum of 12.
        for prod in selected:
            if prod not in current and len(current) < 12:
                current.append(prod)
        request.session['hs_selected_products'] = current
        return redirect('home_service_summary')
    return render(request, 'asopalavapp/home_service_products.html', {'category': category, 'products': products})

def home_service_summary(request):
    """
    Step 4: Show summary of selected products with option to remove any.
    Also display a form to select a preferred service date.
    Additionally, show a random service provider (here, hardcoded as "Ramesh Bhai")
    and a message with timing details.
    """
    hs_selected = request.session.get('hs_selected_products', [])
    products = Product.objects.filter(id__in=hs_selected)
    date_form = HomeServiceDateForm()
    provider = "Ramesh Bhai"
    # For timing, you might show a default time or calculate one.
    timing_message = "Service will be provided on the selected date by " + provider
    context = {
        'products': products,
        'date_form': date_form,
        'provider': provider,
        'timing_message': timing_message
    }
    if request.method == 'POST':
        date_form = HomeServiceDateForm(request.POST)
        if date_form.is_valid():
            # Save the chosen date in session
            request.session['hs_preferred_date'] = str(date_form.cleaned_data['preferred_date'])
            return redirect('home_service_confirm')
    context['date_form'] = date_form
    return render(request, 'asopalavapp/home_service_summary.html', context)

def home_service_remove_product(request, product_id):
    """
    Remove a product from the selected products (stored in session).
    """
    hs_selected = request.session.get('hs_selected_products', [])
    if str(product_id) in hs_selected:
        hs_selected.remove(str(product_id))
        request.session['hs_selected_products'] = hs_selected
    return redirect('home_service_summary')

def home_service_confirm(request):
    """
    Step 5: Finalize the home service request.
    Create a HomeService object (and associate the selected products).
    Then, redirect to the payment page.
    """
    if not request.user.is_authenticated:
        # You can force login if needed.
        return redirect('login')
    hs_info = request.session.get('hs_info', {})
    hs_selected = request.session.get('hs_selected_products', [])
    preferred_date = request.session.get('hs_preferred_date')
    if not (hs_info and hs_selected and preferred_date):
        # Incomplete info: redirect back to start.
        return redirect('home_service_request')
    
    # Create the HomeService record
    hs = HomeService.objects.create(
        user=request.user,
        address=hs_info.get('address'),
        preferred_date=preferred_date,
        status='pending'
    )
    # Add the selected products to the many-to-many field.
    products = Product.objects.filter(id__in=hs_selected)
    hs.selected_products.set(products)
    
    # Clear the session variables (optional)
    for key in ['hs_info', 'hs_selected_products', 'hs_preferred_date']:
        if key in request.session:
            del request.session[key]
    
    # For payment, we fix the amount as 999 rs.
    # You can pass the service id to a payment view.
    return redirect('home_service_payment', service_id=hs.id)

def home_service_payment(request, service_id):
    """
    Step 6: Process payment for home service.
    For this demo, we simulate payment processing.
    After successful payment, update the HomeService status and redirect appropriately.
    """
    hs = HomeService.objects.get(id=service_id, user=request.user)
    if request.method == 'POST':
        # Simulate payment processing (e.g. using a dummy form similar to your dummy_payment)
        hs.status = 'processing'
        hs.save()
        # Redirect to a confirmation or history page.
        return redirect('purchase_history')
    return render(request, 'asopalavapp/home_service_payment.html', {'service': hs})