from django.contrib import admin
from .models import Account, Transaction, JournalEntry, JournalEntryLine, Customer, Vendor


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'type', 'balance', 'is_active')
    list_filter = ('type', 'is_active')
    search_fields = ('code', 'name')
    ordering = ('code',)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('date', 'account', 'type', 'amount', 'description', 'created_by')
    list_filter = ('date', 'type', 'account__type')
    search_fields = ('description', 'reference', 'account__name')
    date_hierarchy = 'date'


class JournalEntryLineInline(admin.TabularInline):
    model = JournalEntryLine
    extra = 1


@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
    list_display = ('date', 'entry_type', 'reference', 'total_debit', 'total_credit', 'is_balanced', 'created_by')
    list_filter = ('date', 'entry_type')
    search_fields = ('reference', 'description')
    date_hierarchy = 'date'
    inlines = [JournalEntryLineInline]
    
    def is_balanced(self, obj):
        return obj.is_balanced()
    is_balanced.boolean = True


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'balance', 'credit_limit', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'email', 'phone')
    ordering = ('name',)


@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'balance', 'payment_terms', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'email', 'phone')
    ordering = ('name',) 