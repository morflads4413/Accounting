from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.http import JsonResponse
from .models import Account, Transaction, JournalEntry, Customer, Vendor
from .forms import AccountForm, TransactionForm, JournalEntryForm, CustomerForm, VendorForm


@login_required
def account_list(request):
    """Display list of accounts."""
    accounts = Account.objects.filter(is_active=True).order_by('code')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        accounts = accounts.filter(
            Q(code__icontains=search_query) |
            Q(name__icontains=search_query) |
            Q(type__icontains=search_query)
        )
    
    # Filter by account type
    account_type = request.GET.get('type', '')
    if account_type:
        accounts = accounts.filter(type=account_type)
    
    context = {
        'accounts': accounts,
        'search_query': search_query,
        'account_type': account_type,
        'account_types': Account.ACCOUNT_TYPES,
    }
    return render(request, 'ledger/account_list.html', context)


@login_required
def account_create(request):
    """Create a new account."""
    if request.method == 'POST':
        form = AccountForm(request.POST)
        if form.is_valid():
            account = form.save(commit=False)
            account.created_by = request.user
            account.save()
            messages.success(request, 'Account created successfully.')
            return redirect('ledger:account_list')
    else:
        form = AccountForm()
    
    context = {
        'form': form,
        'title': 'Create Account',
    }
    return render(request, 'ledger/account_form.html', context)


@login_required
def account_detail(request, pk):
    """Display account details and transactions."""
    account = get_object_or_404(Account, pk=pk)
    transactions = account.transactions.order_by('-date', '-created_at')
    
    # Pagination
    paginator = Paginator(transactions, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Calculate totals
    total_debits = transactions.filter(type='debit').aggregate(total=Sum('amount'))['total'] or 0
    total_credits = transactions.filter(type='credit').aggregate(total=Sum('amount'))['total'] or 0
    
    context = {
        'account': account,
        'page_obj': page_obj,
        'total_debits': total_debits,
        'total_credits': total_credits,
        'current_balance': account.get_balance(),
    }
    return render(request, 'ledger/account_detail.html', context)


@login_required
def account_edit(request, pk):
    """Edit an existing account."""
    account = get_object_or_404(Account, pk=pk)
    if request.method == 'POST':
        form = AccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account updated successfully.')
            return redirect('ledger:account_detail', pk=account.pk)
    else:
        form = AccountForm(instance=account)
    
    context = {
        'form': form,
        'account': account,
        'title': 'Edit Account',
    }
    return render(request, 'ledger/account_form.html', context)


@login_required
def transaction_list(request):
    """Display list of transactions."""
    transactions = Transaction.objects.select_related('account').order_by('-date', '-created_at')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        transactions = transactions.filter(
            Q(description__icontains=search_query) |
            Q(reference__icontains=search_query) |
            Q(account__name__icontains=search_query)
        )
    
    # Filter by account type
    account_type = request.GET.get('account_type', '')
    if account_type:
        transactions = transactions.filter(account__type=account_type)
    
    # Pagination
    paginator = Paginator(transactions, 50)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'account_type': account_type,
        'account_types': Account.ACCOUNT_TYPES,
    }
    return render(request, 'ledger/transaction_list.html', context)


@login_required
def transaction_create(request):
    """Create a new transaction."""
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.created_by = request.user
            transaction.save()
            messages.success(request, 'Transaction created successfully.')
            return redirect('ledger:transaction_list')
    else:
        form = TransactionForm()
    
    context = {
        'form': form,
        'title': 'Create Transaction',
    }
    return render(request, 'ledger/transaction_form.html', context)


@login_required
def transaction_detail(request, pk):
    """Display transaction details."""
    transaction = get_object_or_404(Transaction, pk=pk)
    
    context = {
        'transaction': transaction,
    }
    return render(request, 'ledger/transaction_detail.html', context)


@login_required
def journal_entry_list(request):
    """Display list of journal entries."""
    journal_entries = JournalEntry.objects.select_related('created_by').order_by('-date', '-created_at')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        journal_entries = journal_entries.filter(
            Q(reference__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(journal_entries, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'ledger/journal_entry_list.html', context)


@login_required
def journal_entry_create(request):
    """Create a new journal entry."""
    if request.method == 'POST':
        form = JournalEntryForm(request.POST)
        if form.is_valid():
            journal_entry = form.save(commit=False)
            journal_entry.created_by = request.user
            journal_entry.save()
            messages.success(request, 'Journal entry created successfully.')
            return redirect('ledger:journal_entry_list')
    else:
        form = JournalEntryForm()
    
    context = {
        'form': form,
        'title': 'Create Journal Entry',
    }
    return render(request, 'ledger/journal_entry_form.html', context)


@login_required
def journal_entry_detail(request, pk):
    """Display journal entry details."""
    journal_entry = get_object_or_404(JournalEntry, pk=pk)
    
    context = {
        'journal_entry': journal_entry,
    }
    return render(request, 'ledger/journal_entry_detail.html', context)


@login_required
def customer_list(request):
    """Display list of customers."""
    customers = Customer.objects.filter(is_active=True).order_by('name')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        customers = customers.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    context = {
        'customers': customers,
        'search_query': search_query,
    }
    return render(request, 'ledger/customer_list.html', context)


@login_required
def customer_create(request):
    """Create a new customer."""
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save()
            messages.success(request, 'Customer created successfully.')
            return redirect('ledger:customer_list')
    else:
        form = CustomerForm()
    
    context = {
        'form': form,
        'title': 'Create Customer',
    }
    return render(request, 'ledger/customer_form.html', context)


@login_required
def customer_detail(request, pk):
    """Display customer details."""
    customer = get_object_or_404(Customer, pk=pk)
    
    context = {
        'customer': customer,
    }
    return render(request, 'ledger/customer_detail.html', context)


@login_required
def vendor_list(request):
    """Display list of vendors."""
    vendors = Vendor.objects.filter(is_active=True).order_by('name')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        vendors = vendors.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    context = {
        'vendors': vendors,
        'search_query': search_query,
    }
    return render(request, 'ledger/vendor_list.html', context)


@login_required
def vendor_create(request):
    """Create a new vendor."""
    if request.method == 'POST':
        form = VendorForm(request.POST)
        if form.is_valid():
            vendor = form.save()
            messages.success(request, 'Vendor created successfully.')
            return redirect('ledger:vendor_list')
    else:
        form = VendorForm()
    
    context = {
        'form': form,
        'title': 'Create Vendor',
    }
    return render(request, 'ledger/vendor_form.html', context)


@login_required
def vendor_detail(request, pk):
    """Display vendor details."""
    vendor = get_object_or_404(Vendor, pk=pk)
    
    context = {
        'vendor': vendor,
    }
    return render(request, 'ledger/vendor_detail.html', context)


# API views for AJAX requests
@login_required
def get_account_balance(request, account_id):
    """Get account balance via AJAX."""
    try:
        account = Account.objects.get(id=account_id)
        balance = account.get_balance()
        return JsonResponse({'balance': float(balance)})
    except Account.DoesNotExist:
        return JsonResponse({'error': 'Account not found'}, status=404)


@login_required
def get_accounts_by_type(request, account_type):
    """Get accounts by type via AJAX."""
    accounts = Account.objects.filter(type=account_type, is_active=True).values('id', 'code', 'name')
    return JsonResponse({'accounts': list(accounts)}) 