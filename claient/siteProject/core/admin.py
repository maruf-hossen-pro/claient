

from django.contrib import admin
from .models import Profile, Service, Order, DepositRequest, UserLoginHistory, SupportTicket, Contract
admin.site.register(Contract)
admin.site.register(Profile)
admin.site.register(Service)
admin.site.register(Order)
admin.site.register(DepositRequest)
admin.site.register(UserLoginHistory)
admin.site.register(SupportTicket)
