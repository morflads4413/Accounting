from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.db.models import Sum, Count
from datetime import datetime, timedelta
from ledger.models import Transaction, Account


class HomeView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['user'] = self.request.user
        return context


@login_required
def dashboard(request):
    """Main dashboard view with key metrics."""
    # Get current month's data
    current_month = datetime.now().month
    current_year = datetime.now().year
    
    # Financial metrics
    monthly_income = Transaction.objects.filter(
        account__type='income',
        date__month=current_month,
        date__year=current_year
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    monthly_expenses = Transaction.objects.filter(
        account__type='expense',
        date__month=current_month,
        date__year=current_year
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    # Account balances
    total_assets = Account.objects.filter(type='asset').aggregate(
        total=Sum('balance'))['total'] or 0
    total_liabilities = Account.objects.filter(type='liability').aggregate(
        total=Sum('balance'))['total'] or 0
    
    # Recent transactions
    recent_transactions = Transaction.objects.select_related('account').order_by('-date')[:10]
    
    context = {
        'monthly_income': monthly_income,
        'monthly_expenses': monthly_expenses,
        'net_income': monthly_income - monthly_expenses,
        'total_assets': total_assets,
        'total_liabilities': total_liabilities,
        'equity': total_assets - total_liabilities,
        'recent_transactions': recent_transactions,
        'total_products': 0,  # Placeholder until inventory app is added back
        'low_stock_products': 0,  # Placeholder until inventory app is added back
        'total_employees': 0,  # Placeholder until payroll app is added back
    }
    
    return render(request, 'core/dashboard.html', context) 