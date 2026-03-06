from django.urls import path, include
from rest_framework import routers
from .views import (
    UserViewSet, StudentViewSet, CourseViewSet, EventViewSet, AnnouncementViewSet,
    OrderViewSet, PadRequestViewSet, LibraryViewSet,
    signup, dashboard, admin_dashboard, checkout, today_orders, books
)

router = routers.DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'students', StudentViewSet, basename='student')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'events', EventViewSet, basename='event')
router.register(r'announcements', AnnouncementViewSet, basename='announcement')
router.register(r'library', LibraryViewSet, basename='library')
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'pad-requests', PadRequestViewSet, basename='pad-request')

urlpatterns = [
    # Put specific routes BEFORE router URLs to avoid "today" being treated as an order {pk}
    path('orders/today/', today_orders, name='today-orders'),
    path('books/', books, name='books'),
    path('', include(router.urls)),
    path('signup/', signup, name='signup'),
    path('dashboard/', dashboard, name='dashboard'),
    path('admin/', admin_dashboard, name='admin-dashboard'),
    path('checkout/', checkout, name='checkout'),
]