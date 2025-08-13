
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from core.forms import ContractForm
from .models import Contract, Profile, User, Order, DepositRequest, Service
from django.db.models import Sum
from django.shortcuts import render, get_object_or_404, redirect
from .models import DepositRequest
from django.contrib import messages

def home(request):
    return render(request, 'core/home.html')


@staff_member_required
def index(request):
    return render(request, 'core/base.html')

@staff_member_required
def admin_dashboard(request):
    # Dashboard metrics
    total_users = User.objects.count()
    total_orders = Order.objects.count()
    pending_deposits = DepositRequest.objects.filter(status='Pending').count()
    total_balance = User.objects.aggregate(Sum('profile__balance'))['profile__balance__sum'] or 0.00  # Sum of user balances

    # Get recent orders
    recent_orders = Order.objects.select_related('user', 'service').order_by('-date')[:5]

    context = {
        'total_users': total_users,
        'total_orders': total_orders,
        'pending_deposits': pending_deposits,
        'total_balance': total_balance,
        'recent_orders': recent_orders,
    }

    return render(request, 'core/admin_dashboard.html', context)
#     # return render(request, 'dashboard/admindash.html', context)

@staff_member_required
def manage_services(request):
    # Fetch all services
    services = Service.objects.all()

    if request.method == 'POST':
        # Add new service (Form submission logic here)
        service_type = request.POST.get('service_type')
        service_name = request.POST.get('service_name')
        service_price = request.POST.get('service_price')

        new_service = Service.objects.create(
            service_type=service_type,
            name=service_name,
            price=service_price
        )
        new_service.save()

    return render(request, 'core/manage_services.html', {'services': services})
    # return render(request, 'dashboard/admindash.html', {'services': services})


@staff_member_required
def manage_orders(request):
    # Get all orders
    orders = Order.objects.select_related('user', 'service').all()

    if request.method == 'POST':
        # Update order status
        order_id = request.POST.get('order_id')
        new_status = request.POST.get('new_status')

        order = get_object_or_404(Order, id=order_id)
        order.status = new_status
        order.save()

        # Optionally, send an email notification when an order status changes (e.g., when it’s completed)
        if new_status == 'Completed':
            # Send email logic here if needed
            pass

    return render(request, 'core/manage_orders.html', {'orders': orders})
    # return render(request, 'dashboard/admindash.html', {'orders': orders})

@staff_member_required
def manage_deposits(request):
    # Fetch all pending deposit requests
    deposits = DepositRequest.objects.filter(status='Pending')

    if request.method == 'POST':
        deposit_id = request.POST.get('deposit_id')
        action = request.POST.get('action')  # Approve or Decline

        deposit = get_object_or_404(DepositRequest, id=deposit_id)

        if action == 'approve':
            deposit.status = 'Approved'
            deposit.save()
            # Optionally, update user balance after approval
            user = deposit.user.profile
            user.balance += deposit.amount
            user.save()

        elif action == 'decline':
            deposit.status = 'Declined'
            deposit.save()

    return render(request, 'core/manage_deposits.html', {'deposits': deposits})
    # return render(request, 'dashboard/admindash.html', {'deposits': deposits})


@staff_member_required
def manage_users(request):
    # Get all users
    users = User.objects.all()

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        new_balance = request.POST.get('new_balance')

        user = get_object_or_404(User, id=user_id)
        user.profile.balance = new_balance
        user.profile.save()

    return render(request, 'core/manage_users.html', {'users': users})
    # return render(request, 'dashboard/admindash.html', {'users': users})

@staff_member_required
def add_service(request):
    if request.method == 'POST':
        service_type = request.POST.get('service_type')
        service_name = request.POST.get('service_name')
        service_price = request.POST.get('service_price')

        # Create a new service
        new_service = Service.objects.create(
            service_type=service_type,
            name=service_name,
            price=service_price
        )
        new_service.save()
        # Redirect to the services page after adding the service
        return redirect('manage_services')
    return render(request, 'core/add_service.html')


@staff_member_required
def edit_service(request, service_id):
    # Retrieve the service object by its ID
    service = get_object_or_404(Service, id=service_id)

    if request.method == 'POST':
        # Get updated values from the form
        service_type = request.POST.get('service_type')
        service_name = request.POST.get('service_name')
        service_price = request.POST.get('service_price')

        # Update the service
        service.service_type = service_type
        service.name = service_name
        service.price = service_price
        service.save()

        # Redirect to the service management page after editing
        return redirect('manage_services')

    # Render the edit service form with current service data
    return render(request, 'core/edit_service.html', {'service': service})

@staff_member_required
def delete_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    service.delete()

    messages.success(request, 'Service deleted successfully!')
    return redirect('manage_services')



@staff_member_required
def edit_user_balance(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    profile = user.profile
    if request.method == 'POST':
        new_balance = request.POST.get('balance')
        if new_balance is not None:
            profile.balance = new_balance
            profile.save()
            return redirect('manage_users')
        else:
            # handle missing balance input
            messages.error(request, "Balance is required")
    # render form with current balance
    return render(request, 'core/edit_user_balance.html', {'user': user})

@staff_member_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('new_status')
        order.status = new_status
        order.save()

        # Add success message and redirect
        messages.success(request, f"Order {order.id} status updated to {new_status}.")
        return redirect('manage_orders')

    return render(request, 'core/update_order_status.html', {'order': order})

@staff_member_required
def approve_deposit(request, deposit_id):
    deposit = get_object_or_404(DepositRequest, id=deposit_id)

    deposit.status = 'Approved'
    deposit.save()

    user_profile = deposit.user.profile
    user_profile.balance += deposit.amount
    user_profile.save()
    messages.success(request, f"Deposit request {deposit.id} approved successfully.")
    return redirect('manage_deposits')

@staff_member_required
def decline_deposit(request, deposit_id):
    deposit = get_object_or_404(DepositRequest, id=deposit_id)

    deposit.status = 'Declined'
    deposit.save()
    messages.success(request, f"Deposit request {deposit.id} has been declined.")

    return redirect('manage_deposits')


def contract_form_view(request):
    if request.method == 'POST':
        form = ContractForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contract_list')
    else:
        form = ContractForm()
    return render(request, 'contact/contract_form.html', {'form': form})

@staff_member_required
def contract_list_view(request):
    contracts = Contract.objects.all().order_by('-created_at')
    return render(request, 'contact/contract_list.html', {'contracts': contracts})
