
from django.urls import path
from orders.views import *

urlpatterns = [
    path('create/', CreateOrderView.as_view()),
    path('my-orders/', MyOrdersView.as_view()),
    path('admin/orders/', AdminOrdersView.as_view()),
    path('admin/orders/<int:pk>/status/', ApproveRejectOrderView.as_view()),
]

