from rest_framework import viewsets, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date
from .models import Course, Event, Announcement, Order, PadRequest, Library, CartItem, Book
from .serializers import (
    UserSerializer, SignupSerializer, CourseSerializer, 
    EventSerializer, AnnouncementSerializer, OrderSerializer, 
    PadRequestSerializer, LibrarySerializer, CartItemSerializer, BookSerializer
)
from django.db.models import Count, Q
from rest_framework.authtoken.models import Token

# utility helpers
to_import = True
from .utils import success_response, error_response

# helper base classes
class ResponseMixin:
    """Mixin providing convenience methods for API responses."""

    def success(self, message="", data=None, status_code=status.HTTP_200_OK):
        return success_response(message, data, status_code)

    def error(self, message="", errors=None, status_code=status.HTTP_400_BAD_REQUEST):
        return error_response(message, errors, status_code)


class BaseModelViewSet(ResponseMixin, viewsets.ModelViewSet):
    """Common behaviour for most model-backed viewsets."""

    def list(self, request, *args, **kwargs):
        resp = super().list(request, *args, **kwargs)
        return self.success("List retrieved", resp.data, resp.status_code)

    def retrieve(self, request, *args, **kwargs):
        resp = super().retrieve(request, *args, **kwargs)
        return self.success("Detail retrieved", resp.data, resp.status_code)

    def create(self, request, *args, **kwargs):
        resp = super().create(request, *args, **kwargs)
        return self.success("Created successfully", resp.data, resp.status_code)

    def update(self, request, *args, **kwargs):
        resp = super().update(request, *args, **kwargs)
        return self.success("Updated successfully", resp.data, resp.status_code)

    def partial_update(self, request, *args, **kwargs):
        resp = super().partial_update(request, *args, **kwargs)
        return self.success("Updated successfully", resp.data, resp.status_code)

    def destroy(self, request, *args, **kwargs):
        super().destroy(request, *args, **kwargs)
        return self.success("Deleted successfully", {}, status.HTTP_204_NO_CONTENT)


class BaseReadOnlyModelViewSet(ResponseMixin, viewsets.ReadOnlyModelViewSet):
    def list(self, request, *args, **kwargs):
        resp = super().list(request, *args, **kwargs)
        return self.success("List retrieved", resp.data, resp.status_code)

    def retrieve(self, request, *args, **kwargs):
        resp = super().retrieve(request, *args, **kwargs)
        return self.success("Detail retrieved", resp.data, resp.status_code)


# Authentication Views
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return success_response(
            "User registered successfully",
            {'user': UserSerializer(user).data, 'token': token.key},
            status.HTTP_201_CREATED,
        )
    return error_response("Validation failed", serializer.errors, status.HTTP_400_BAD_REQUEST)

# Auth User ViewSet
class UserViewSet(BaseModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['get'])
    def current_user(self, request):
        serializer = self.get_serializer(request.user)
        return self.success("Current user", serializer.data)

# Students are a subset of User (non-staff) for frontend convenience
class StudentViewSet(BaseModelViewSet):
    queryset = User.objects.filter(is_staff=False)
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['username', 'email', 'first_name', 'last_name']

    def get_queryset(self):
        if self.request.user.is_staff:
            return User.objects.filter(is_staff=False)
        return User.objects.filter(pk=self.request.user.pk, is_staff=False)

# Courses
class CourseViewSet(BaseReadOnlyModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['name', 'description']

# Events
class EventViewSet(BaseReadOnlyModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['name']

    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Get count of upcoming active events (date >= today)."""
        today = date.today()
        upcoming_count = Event.objects.filter(
            date__gte=today,
            status='active'
        ).count()
        
        return self.success(
            "Upcoming events count fetched successfully",
            {'count': upcoming_count}
        )

# Announcements
class AnnouncementViewSet(BaseReadOnlyModelViewSet):
    queryset = Announcement.objects.all().order_by('-timestamp')
    serializer_class = AnnouncementSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['title', 'description']

# Library
class LibraryViewSet(BaseReadOnlyModelViewSet):
    queryset = Library.objects.all()
    serializer_class = LibrarySerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['title', 'author', 'category']

    @action(detail=False, methods=['get'])
    def search(self, request):
        query = request.query_params.get('q', '')
        if query:
            queryset = Library.objects.filter(
                Q(title__icontains=query) |
                Q(author__icontains=query) |
                Q(category__icontains=query)
            )
        else:
            queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return self.success("Search results", serializer.data)

    @action(detail=False, methods=['get'])
    def available(self, request):
        queryset = Library.objects.filter(available_copies__gt=0)
        serializer = self.get_serializer(queryset, many=True)
        return self.success("Available books", serializer.data)

# Orders (Canteen)
class OrderViewSet(BaseModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['item_name', 'order_status', 'payment_status']

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def history(self, request):
        queryset = self.get_queryset().order_by('-created_at')
        serializer = self.get_serializer(queryset, many=True)
        return self.success("Order history", serializer.data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def today_orders(request):
    """Return the number of orders created today."""
    today = timezone.now().date()
    count = Order.objects.filter(created_at__date=today).count()

    data = {
        "count": count,
        "results": [],
    }

    return success_response("Today's orders retrieved", data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def books(request):
    """Return available books for dashboard."""
    queryset = Book.objects.filter(available=True).order_by('-created_at')
    serializer = BookSerializer(queryset, many=True)

    return Response(
        {
            "success": True,
            "data": {
                "count": queryset.count(),
                "results": serializer.data,
            },
        }
    )

# Pad Requests
class PadRequestViewSet(BaseModelViewSet):
    queryset = PadRequest.objects.all()
    serializer_class = PadRequestSerializer
    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ['status', 'reason']

    def get_queryset(self):
        return PadRequest.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def pending(self, request):
        queryset = self.get_queryset().filter(status='Pending')
        serializer = self.get_serializer(queryset, many=True)
        return self.success("Pending requests", serializer.data)


# Checkout endpoint
@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def checkout(request):
    """Process a checkout request.

    Accepts a list of cart items and a payment method. If no list is
    provided the system will look up CartItem objects for the current user.
    """

    user = request.user
    payload_items = request.data.get('cart_items')
    payment_method = request.data.get('payment_method')

    if payment_method not in ['UPI', 'COD']:
        return error_response('Invalid or missing payment_method')

    if payload_items is not None:
        items = payload_items
        use_model = False
    else:
        items = CartItem.objects.filter(user=user)
        use_model = True

    if not items:
        return error_response('No items to checkout')

    total_amount = 0
    item_names = []
    total_quantity = 0
    for entry in items:
        if use_model:
            name = entry.item_name
            qty = entry.quantity
        else:
            name = entry.get('item_name')
            qty = entry.get('quantity')
        try:
            qty = int(qty)
        except (TypeError, ValueError):
            return error_response('Invalid quantity in cart item')
        item_names.append(name)
        total_quantity += qty
        total_amount += qty

    payment_status = 'Paid' if payment_method == 'UPI' else 'Pending'

    order = Order.objects.create(
        user=user,
        item_name=';'.join(item_names),
        quantity=total_quantity,
        total_amount=total_amount,
        payment_method=payment_method,
        payment_status=payment_status,
        order_status='Placed'
    )

    if use_model:
        items.delete()

    serializer = OrderSerializer(order)
    return success_response('Order created', serializer.data, status.HTTP_201_CREATED)


# Dashboard
@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def dashboard(request):
    user_orders_count = Order.objects.filter(user=request.user).count()
    user_requests_count = PadRequest.objects.filter(user=request.user).count()
    pending_requests = PadRequest.objects.filter(user=request.user, status='Pending').count()
    
    events_count = Event.objects.count()
    announcements = Announcement.objects.all().order_by('-timestamp')[:5]
    
    dashboard_data = {
        'user': UserSerializer(request.user).data,
        'orders': user_orders_count,
        'pad_requests': user_requests_count,
        'pending_requests': pending_requests,
        'events': events_count,
        'recent_announcements': AnnouncementSerializer(announcements, many=True).data,
    }
    
    return success_response('Dashboard data', dashboard_data)

# Admin Panel
@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def admin_dashboard(request):
    if not request.user.is_staff:
        return error_response('Admin access required', status_code=status.HTTP_403_FORBIDDEN)
    
    admin_data = {
        'total_users': User.objects.count(),
        'total_orders': Order.objects.count(),
        'total_events': Event.objects.count(),
        'total_announcements': Announcement.objects.count(),
        'total_courses': Course.objects.count(),
        'total_library_books': Library.objects.count(),
        'pending_pad_requests': PadRequest.objects.filter(status='Pending').count(),
        'approved_pad_requests': PadRequest.objects.filter(status='Approved').count(),
        'rejected_pad_requests': PadRequest.objects.filter(status='Rejected').count(),
        'available_library_books': Library.objects.filter(available_copies__gt=0).count(),
    }
    
    return success_response('Admin dashboard data', admin_data)