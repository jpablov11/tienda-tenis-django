from django.db import models
from django.contrib.auth.models import User

class Sneaker(models.Model):
    brand = models.CharField(max_length=50)        
    model = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='sneakers/', blank=True, null=True)
    available_sizes = models.CharField(max_length=200, help_text="Tallas separadas por coma, ej: 7,8,9,10")

    def __str__(self):
        return f"{self.brand} {self.model}"

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    sneaker = models.ForeignKey(Sneaker, on_delete=models.CASCADE)
    size = models.CharField(max_length=10)  # Talla seleccionada (ej: "9")
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.sneaker} (Size: {self.size})"
