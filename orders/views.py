from rest_framework import generics, permissions
from .models import Order
from .serializers import OrderSerializer, OrderStatusUpdateSerializer

class CreateOrderView(generics.CreateAPIView):
    serializer_class = OrderSerializer
    

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class MyOrdersView(generics.ListAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

class AdminOrdersView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        return Order.objects.all().order_by('-created_at')

class ApproveRejectOrderView(generics.UpdateAPIView):
    serializer_class = OrderStatusUpdateSerializer
    permission_classes = [permissions.IsAdminUser]
    queryset = Order.objects.all()

    def perform_update(self, serializer):
        serializer.save(approved_by=self.request.user)
