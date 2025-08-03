from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Company, UserProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_staff', 'is_accountant', 'is_manager')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'is_accountant', 'is_manager')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('phone', 'is_accountant', 'is_manager')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('phone', 'is_accountant', 'is_manager')}),
    )
    search_fields = ('email', 'username', 'first_name', 'last_name')
    ordering = ('email',)


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'tax_id', 'created_at')
    search_fields = ('name', 'email', 'tax_id')
    list_filter = ('created_at',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'company', 'department', 'position')
    search_fields = ('user__email', 'user__username', 'department', 'position')
    list_filter = ('company', 'department') 