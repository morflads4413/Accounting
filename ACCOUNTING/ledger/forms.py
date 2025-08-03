from django import forms
from django.core.exceptions import ValidationError
from decimal import Decimal
from .models import Account, Transaction, JournalEntry, JournalEntryLine, Customer, Vendor


class AccountForm(forms.ModelForm):
    """Form for creating and editing accounts."""
    
    class Meta:
        model = Account
        fields = ['code', 'name', 'type', 'parent', 'description', 'is_active']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 1000'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Account name'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
            'parent': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Account description'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_code(self):
        code = self.cleaned_data['code']
        if not code.isalnum():
            raise ValidationError('Account code must contain only letters and numbers.')
        return code.upper()
    
    def clean(self):
        cleaned_data = super().clean()
        parent = cleaned_data.get('parent')
        account_type = cleaned_data.get('type')
        
        if parent and parent.type != account_type:
            raise ValidationError('Parent account must be of the same type.')
        
        return cleaned_data


class TransactionForm(forms.ModelForm):
    """Form for creating and editing transactions."""
    
    class Meta:
        model = Transaction
        fields = ['date', 'account', 'type', 'amount', 'description', 'reference']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'account': forms.Select(attrs={'class': 'form-select'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control currency-input', 'step': '0.01', 'min': '0.01'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Transaction description'}),
            'reference': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Reference number or code'}),
        }
    
    def clean_amount(self):
        amount = self.cleaned_data['amount']
        if amount <= 0:
            raise ValidationError('Amount must be greater than zero.')
        return amount


class JournalEntryForm(forms.ModelForm):
    """Form for creating and editing journal entries."""
    
    class Meta:
        model = JournalEntry
        fields = ['date', 'entry_type', 'reference', 'description']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'entry_type': forms.Select(attrs={'class': 'form-select'}),
            'reference': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Reference number'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Journal entry description'}),
        }


class JournalEntryLineForm(forms.ModelForm):
    """Form for individual lines in a journal entry."""
    
    class Meta:
        model = JournalEntryLine
        fields = ['account', 'debit_amount', 'credit_amount', 'description']
        widgets = {
            'account': forms.Select(attrs={'class': 'form-select'}),
            'debit_amount': forms.NumberInput(attrs={'class': 'form-control currency-input', 'step': '0.01', 'min': '0'}),
            'credit_amount': forms.NumberInput(attrs={'class': 'form-control currency-input', 'step': '0.01', 'min': '0'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Line description'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        debit_amount = cleaned_data.get('debit_amount', Decimal('0'))
        credit_amount = cleaned_data.get('credit_amount', Decimal('0'))
        
        if debit_amount == 0 and credit_amount == 0:
            raise ValidationError('Either debit or credit amount must be greater than zero.')
        
        if debit_amount > 0 and credit_amount > 0:
            raise ValidationError('Cannot have both debit and credit amounts.')
        
        return cleaned_data


class CustomerForm(forms.ModelForm):
    """Form for creating and editing customers."""
    
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone', 'address', 'tax_id', 'credit_limit', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Customer name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'customer@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone number'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Customer address'}),
            'tax_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tax ID or VAT number'}),
            'credit_limit': forms.NumberInput(attrs={'class': 'form-control currency-input', 'step': '0.01', 'min': '0'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data['email']
        if email:
            # Check if email is already used by another customer
            if Customer.objects.filter(email=email).exclude(pk=self.instance.pk if self.instance else None).exists():
                raise ValidationError('A customer with this email already exists.')
        return email


class VendorForm(forms.ModelForm):
    """Form for creating and editing vendors."""
    
    class Meta:
        model = Vendor
        fields = ['name', 'email', 'phone', 'address', 'tax_id', 'payment_terms', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Vendor name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'vendor@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone number'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Vendor address'}),
            'tax_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tax ID or VAT number'}),
            'payment_terms': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Net 30'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data['email']
        if email:
            # Check if email is already used by another vendor
            if Vendor.objects.filter(email=email).exclude(pk=self.instance.pk if self.instance else None).exists():
                raise ValidationError('A vendor with this email already exists.')
        return email


# Formset for journal entry lines
JournalEntryLineFormSet = forms.inlineformset_factory(
    JournalEntry,
    JournalEntryLine,
    form=JournalEntryLineForm,
    extra=2,
    can_delete=True,
    fields=['account', 'debit_amount', 'credit_amount', 'description']
)


class TransactionSearchForm(forms.Form):
    """Form for searching transactions."""
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search transactions...'
        })
    )
    account_type = forms.ChoiceField(
        choices=[('', 'All Types')] + Account.ACCOUNT_TYPES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    min_amount = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.01',
            'placeholder': 'Min amount'
        })
    )
    max_amount = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.01',
            'placeholder': 'Max amount'
        })
    )


class AccountSearchForm(forms.Form):
    """Form for searching accounts."""
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search accounts...'
        })
    )
    account_type = forms.ChoiceField(
        choices=[('', 'All Types')] + Account.ACCOUNT_TYPES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    is_active = forms.ChoiceField(
        choices=[('', 'All'), ('True', 'Active'), ('False', 'Inactive')],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    ) 