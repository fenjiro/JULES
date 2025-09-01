from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, SellerProfile, CustomerProfile, Category, Product, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    inlines = [OrderItemInline]

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'seller', 'price', 'stock', 'is_visible')
    list_filter = ('is_visible', 'created_at')
    list_editable = ('price', 'stock', 'is_visible')
    search_fields = ('title', 'description')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

class SellerProfileInline(admin.StackedInline):
    model = SellerProfile
    can_delete = False

class CustomerProfileInline(admin.StackedInline):
    model = CustomerProfile
    can_delete = False

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        (None, {'fields': ('role',)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (None, {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'role')
    list_filter = ('role', 'is_staff', 'is_superuser', 'groups')
    inlines = []

    def get_inlines(self, request, obj=None):
        if obj:
            if obj.role == 'seller':
                return [SellerProfileInline]
            elif obj.role == 'customer':
                return [CustomerProfileInline]
        return super().get_inlines(request, obj)

admin.site.register(SellerProfile)
admin.site.register(CustomerProfile)
admin.site.register(OrderItem)
