from django.db import models
from django.contrib.auth.models import User

# Courses
class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

# Events
class Event(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    image = models.URLField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=[('active', 'Active'), ('inactive', 'Inactive'), ('cancelled', 'Cancelled')],
        default='active'
    )

    def __str__(self):
        return self.name

# Announcements
class Announcement(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    priority = models.CharField(max_length=20, choices=[('Default','Default'),('Important','Important'),('Urgent','Urgent')])
    timestamp = models.DateTimeField(auto_now_add=True)

# Library
class Library(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    isbn = models.CharField(max_length=13, blank=True)
    available_copies = models.PositiveIntegerField(default=1)
    total_copies = models.PositiveIntegerField(default=1)
    published_date = models.DateField(blank=True, null=True)
    category = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return self.title


# Books (for dashboard)
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.author}"


# Canteen Orders
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    # checkout/payment extension fields
    total_amount = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )
    payment_method = models.CharField(
        max_length=10,
        choices=[('UPI', 'UPI'), ('COD', 'COD')],
        default='COD'
    )
    payment_status = models.CharField(
        max_length=10,
        choices=[('Paid', 'Paid'), ('Pending', 'Pending')],
        default='Pending'
    )
    order_status = models.CharField(
        max_length=20,
        choices=[('Placed', 'Placed'), ('Processing', 'Processing'), ('Delivered', 'Delivered')],
        default='Placed'
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.item_name} - {self.user.username}"

# A simple cart model used during checkout; does not interfere with existing orders
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-added_at']

    def __str__(self):
        return f"{self.item_name} x{self.quantity} ({self.user.username})"

class PadRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reason = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')],
        default='Pending',
    )
    # Keep existing date field for compatibility, but add a more precise timestamp.
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        # First 20 characters of the reason, as requested
        preview = (self.reason or '')[:20]
        return f"{self.user.username} - {preview}"