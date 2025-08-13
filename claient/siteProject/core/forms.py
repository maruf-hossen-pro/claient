from django import forms
from .models import Contract

class ContractForm(forms.ModelForm):
    class Meta:
        model = Contract
        fields = ['name', 'email', 'phone', 'address', 'details']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                
            }),
            'details': forms.Textarea(attrs={
                'class': 'form-control',
                
                'rows': 4
            }),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'phone': 'Phone Number',
            'address': 'Address',
            'details': 'Contract Details',
        }
        
        
        
        from django import forms
from .models import Service, Profile, Order, DepositRequest

# Form for managing services
class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['service_type', 'name', 'price']

# Form for updating a user's balance
class UserBalanceForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['balance']

# Form for updating an order's status
class OrderStatusForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['status']

# Form for handling deposit actions (e.g., approve/decline)
# Note: This form is a bit more complex as it doesn't directly map to a model field.
# A simpler solution for this use case is to handle the logic in the view, as was done in the refactored example.
# However, for a form-based approach, you might do something like this:
class DepositActionForm(forms.Form):
    action = forms.CharField(max_length=10, widget=forms.HiddenInput())
