from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.index, name='home'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('services/', views.manage_services, name='manage_services'),
    path('orders/', views.manage_orders, name='manage_orders'),
    path('deposits/', views.manage_deposits, name='manage_deposits'),
    path('users/', views.manage_users, name='manage_users'),
    path('services/edit/<int:service_id>/', views.edit_service, name='edit_service'),
    path('services/delete/<int:service_id>/', views.delete_service, name='delete_service'),
    path('services/add/', views.add_service, name='add_service'),
    path('users/edit/<int:user_id>/', views.edit_user_balance, name='edit_user_balance'),
    
    path('users/edit/<int:user_id>/', views.edit_user_balance, name='edit_user_balance'),
    
    path('orders/update/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('contract/add/', views.contract_form_view, name='contract_form'),
    path('contract/list/', views.contract_list_view, name='contract_list'),    
    path('deposits/approve/<int:deposit_id>/', views.approve_deposit, name='approve_deposit'),  # Define this line
    path('deposits/decline/<int:deposit_id>/', views.decline_deposit, name='decline_deposit'),
]
