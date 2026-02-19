from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TablesViewSet, OrdersViewSet
from .menus_views import menus_list_create, menus_detail
from .order_events_views import orders_events_list_create, orders_events_detail

router = DefaultRouter()
router.register(r"tables", TablesViewSet, basename="tables")
router.register(r"orders", OrdersViewSet, basename="orders")

urlpatterns = [
    path("menus/", menus_list_create),
    path("menus/<str:id>/", menus_detail),
    path("orders-events/", orders_events_list_create),
    path("orders-events/<str:id>/", orders_events_detail),
]
urlpatterns += router.urls