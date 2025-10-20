from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Sneaker, CartItem

def home(request):
    sneakers = Sneaker.objects.all()
    return render(request, 'sneakers/home.html', {'sneakers': sneakers})

def sneaker_detail(request, sneaker_id):
    sneaker = get_object_or_404(Sneaker, id=sneaker_id)
    sizes = sneaker.available_sizes.split(',') if sneaker.available_sizes else []
    return render(request, 'sneakers/detail.html', {
        'sneaker': sneaker,
        'sizes': sizes
    })

def add_to_cart(request, sneaker_id):
    if not request.user.is_authenticated:
        messages.error(request, "Debes iniciar sesión para agregar productos al carrito.")
        return redirect('login')
    
    sneaker = get_object_or_404(Sneaker, id=sneaker_id)
    size = request.POST.get('size')
    if not size:
        messages.error(request, "Debes seleccionar una talla.")
        return redirect('sneaker_detail', sneaker_id=sneaker_id)

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        sneaker=sneaker,
        size=size,
        defaults={'quantity': 1}
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f"{sneaker.brand} {sneaker.model} (Talla {size}) añadido al carrito.")
    return redirect('cart')

@login_required
def cart(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum(item.sneaker.price * item.quantity for item in cart_items)
    return render(request, 'sneakers/cart.html', {
        'cart_items': cart_items,
        'total': total
    })

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")
    return render(request, 'sneakers/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()
    messages.success(request, "Artículo eliminado del carrito.")
    return redirect('cart')