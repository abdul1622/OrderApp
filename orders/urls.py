from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', obtain_auth_token),
    path('api/orders/', include('orders.urls')),
]


from django.urls import path
from orders.views import *

urlpatterns = [
    path('create/', CreateOrderView.as_view()),
    path('my-orders/', MyOrdersView.as_view()),
    path('admin/orders/', AdminOrdersView.as_view()),
    path('admin/orders/<int:pk>/status/', ApproveRejectOrderView.as_view()),
]

