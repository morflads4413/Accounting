from django.core.management.base import BaseCommand
from ledger.models import Account


class Command(BaseCommand):
    help = 'Set up initial chart of accounts'

    def handle(self, *args, **options):
        self.stdout.write('Setting up initial chart of accounts...')
        
        # Create parent accounts
        accounts_data = [
            # Assets
            {'code': '1000', 'name': 'Current Assets', 'type': 'asset', 'parent': None},
            {'code': '2000', 'name': 'Fixed Assets', 'type': 'asset', 'parent': None},
            
            # Liabilities
            {'code': '3000', 'name': 'Current Liabilities', 'type': 'liability', 'parent': None},
            {'code': '4000', 'name': 'Long-term Liabilities', 'type': 'liability', 'parent': None},
            
            # Equity
            {'code': '5000', 'name': 'Owner Equity', 'type': 'equity', 'parent': None},
            
            # Income
            {'code': '6000', 'name': 'Revenue', 'type': 'income', 'parent': None},
            
            # Expenses
            {'code': '7000', 'name': 'Operating Expenses', 'type': 'expense', 'parent': None},
            {'code': '8000', 'name': 'Cost of Goods Sold', 'type': 'expense', 'parent': None},
        ]
        
        # Create parent accounts
        parent_accounts = {}
        for data in accounts_data:
            account, created = Account.objects.get_or_create(
                code=data['code'],
                defaults={
                    'name': data['name'],
                    'type': data['type'],
                    'parent': data['parent'],
                    'description': f'Parent account for {data["name"]}',
                    'is_active': True,
                }
            )
            parent_accounts[data['code']] = account
            if created:
                self.stdout.write(f'Created account: {account.code} - {account.name}')
        
        # Create sub-accounts
        sub_accounts_data = [
            # Current Assets
            {'code': '1100', 'name': 'Cash', 'type': 'asset', 'parent': '1000'},
            {'code': '1200', 'name': 'Accounts Receivable', 'type': 'asset', 'parent': '1000'},
            {'code': '1300', 'name': 'Inventory', 'type': 'asset', 'parent': '1000'},
            {'code': '1400', 'name': 'Prepaid Expenses', 'type': 'asset', 'parent': '1000'},
            
            # Fixed Assets
            {'code': '2100', 'name': 'Equipment', 'type': 'asset', 'parent': '2000'},
            {'code': '2200', 'name': 'Buildings', 'type': 'asset', 'parent': '2000'},
            {'code': '2300', 'name': 'Vehicles', 'type': 'asset', 'parent': '2000'},
            {'code': '2400', 'name': 'Accumulated Depreciation', 'type': 'asset', 'parent': '2000'},
            
            # Current Liabilities
            {'code': '3100', 'name': 'Accounts Payable', 'type': 'liability', 'parent': '3000'},
            {'code': '3200', 'name': 'Short-term Loans', 'type': 'liability', 'parent': '3000'},
            {'code': '3300', 'name': 'Accrued Expenses', 'type': 'liability', 'parent': '3000'},
            
            # Long-term Liabilities
            {'code': '4100', 'name': 'Long-term Loans', 'type': 'liability', 'parent': '4000'},
            {'code': '4200', 'name': 'Mortgages', 'type': 'liability', 'parent': '4000'},
            
            # Owner Equity
            {'code': '5100', 'name': 'Owner Investment', 'type': 'equity', 'parent': '5000'},
            {'code': '5200', 'name': 'Retained Earnings', 'type': 'equity', 'parent': '5000'},
            {'code': '5300', 'name': 'Owner Draws', 'type': 'equity', 'parent': '5000'},
            
            # Revenue
            {'code': '6100', 'name': 'Sales Revenue', 'type': 'income', 'parent': '6000'},
            {'code': '6200', 'name': 'Service Revenue', 'type': 'income', 'parent': '6000'},
            {'code': '6300', 'name': 'Interest Income', 'type': 'income', 'parent': '6000'},
            
            # Operating Expenses
            {'code': '7100', 'name': 'Rent Expense', 'type': 'expense', 'parent': '7000'},
            {'code': '7200', 'name': 'Utilities', 'type': 'expense', 'parent': '7000'},
            {'code': '7300', 'name': 'Salaries and Wages', 'type': 'expense', 'parent': '7000'},
            {'code': '7400', 'name': 'Office Supplies', 'type': 'expense', 'parent': '7000'},
            {'code': '7500', 'name': 'Insurance', 'type': 'expense', 'parent': '7000'},
            {'code': '7600', 'name': 'Depreciation', 'type': 'expense', 'parent': '7000'},
            
            # Cost of Goods Sold
            {'code': '8100', 'name': 'Cost of Goods Sold', 'type': 'expense', 'parent': '8000'},
        ]
        
        # Create sub-accounts
        for data in sub_accounts_data:
            parent = parent_accounts.get(data['parent'])
            if parent:
                account, created = Account.objects.get_or_create(
                    code=data['code'],
                    defaults={
                        'name': data['name'],
                        'type': data['type'],
                        'parent': parent,
                        'description': f'Sub-account for {data["name"]}',
                        'is_active': True,
                    }
                )
                if created:
                    self.stdout.write(f'Created account: {account.code} - {account.name}')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully set up initial chart of accounts')
        ) 