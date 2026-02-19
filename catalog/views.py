from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Tables, Orders
from .serializers import TablesSerializer, OrdersSerializer
from .permissions import IsAdminOrReadOnly

class TablesViewSet(viewsets.ModelViewSet):
    queryset = Tables.objects.all().order_by("id")
    serializer_class = TablesSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["name"]
    ordering_fields = ["id", "name", "capacity", "is_avalible", "created_at"]

class OrdersViewSet(viewsets.ModelViewSet):
    queryset = Orders.objects.select_related("Tables").all().order_by("-id")
    serializer_class = OrdersSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["table"]
    search_fields = ["items_summary", "status", "table__name"]
    ordering_fields = ["id", "total", "items_summary", "status", "created_at"]

    def get_permissions(self):
        if self.action == "list":
            return [AllowAny()]
        return super().get_permissions()