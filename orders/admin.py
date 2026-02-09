from django.contrib import admin
from .models import Order

# Register your models here.
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'user', 'status', 'amount', 'created_at']
    list_filter = ['status']
    search_fields = ['title', 'user__username']
