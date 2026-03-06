# EduBites Backend API Documentation

> All endpoints return a standardized JSON envelope with `success`, `message` and `data` keys.  
> Examples below illustrate the pattern.


## Frontend Routes → Backend API Mapping

### 1. Authentication Routes

#### POST /api/signup/
  ```json
  {
    "username": "string",
    "email": "string",
    "password": "string (min 8 chars)",
    "password_confirm": "string",
    "first_name": "string (optional)",
    "last_name": "string (optional)"
  }
  ```
- **Response** (201 Created):
  ```json
  {
    "user": {
      "first_name": "string",
      "last_name": "string"
    },
    "token": "auth_token_string",
    "message": "User registered successfully"
  }
### Checkout & Payment

#### POST /api/checkout/
- **Description**: Create an order from provided cart items or the user's CartItem records
- **Request Body**:
  ```json
  {
    "cart_items": [
      {"item_name": "string", "quantity": 1},
      ...
    ],
    "payment_method": "UPI" | "COD"
  }
  ```
  *`cart_items` may be omitted if the user has CartItem objects stored.*
- **Response** (201 Created):
  ```json
  {
    "id": 10,
    "user": 1,
    "user_username": "student1",
    "item_name": "item1;item2",
    "quantity": 3,
    "total_amount": "3.00",
    "payment_method": "COD",
    "payment_status": "Pending",
    "order_status": "Placed",
    "created_at": "2026-03-03T21:00:00Z"
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session


#### POST /api/login/
- **Description**: User login
- **Frontend Route**: `/login`
- **Request Body**:
  ```json
  {
    "username": "string",
    "password": "string"
  }
  ```
- **Response** (200 OK):
  ```json
  {
    "success": true,
    "message": "Login successful",
    "data": {
      "user": {
        "id": 1,
        "username": "string",
        "email": "string",
        "first_name": "string",
        "last_name": "string"
      },
      "token": "auth_token_string"
    }
  }
  ```
- **Permissions**: AllowAny

---

### 2. Dashboard Route

#### GET /api/dashboard/
- **Description**: Get dashboard summary data
- **Frontend Route**: `/` (Dashboard)
- **Response** (200 OK):
  ```json
  {
    "user": {
      "id": 1,
      "username": "string",
      "email": "string",
      "first_name": "string",
      "last_name": "string"
    },
    "orders": 5,
    "pad_requests": 2,
    "pending_requests": 1,
    "events": 10,
    "recent_announcements": [
      {
        "id": 1,
        "title": "string",
        "description": "string",
        "priority": "Default|Important|Urgent",
        "timestamp": "2025-03-03T12:00:00Z"
      }
    ]
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

---

### 3. Events Routes

#### GET /api/events/
- **Description**: List all events
- **Frontend Route**: `/events`
- **Query Parameters**:
  - `page` (optional): Page number
  - `limit` (optional): Items per page (default: 20)
- **Response** (200 OK):
  ```json
  {
    "success": true,
    "message": "List retrieved",
    "data": {
      "count": 10,
      "next": "http://api/events/?page=2",
      "previous": null,
      "results": [
        {
          "id": 1,
          "name": "string",
          "date": "2025-03-10",
          "time": "10:30:00",
          "image": "http://example.com/image.jpg"
        }
      ]
    }
  }
  ```
- **Permissions**: AllowAny

#### GET /api/events/<int:id>/
- **Description**: Retrieve specific event
- **Response** (200 OK):
  ```json
  {
    "id": 1,
    "name": "string",
    "date": "2025-03-10",
    "time": "10:30:00",
    "image": "http://example.com/image.jpg"
  }
  ```
- **Permissions**: AllowAny

---

### 4. Library Routes

#### GET /api/library/
- **Description**: List all library books
- **Frontend Route**: `/library`
- **Query Parameters**:
  - `page` (optional): Page number
  - `limit` (optional): Items per page (default: 20)
- **Response** (200 OK):
  ```json
  {
    "count": 50,
    "next": "http://api/library/?page=2",
    "previous": null,
    "results": [
      {
        "id": 1,
        "title": "string",
        "author": "string",
        "description": "string",
        "isbn": "string",
        "available_copies": 2,
        "total_copies": 5,
        "published_date": "2020-01-01",
        "category": "string"
      }
    ]
  }
  ```
- **Permissions**: AllowAny

#### GET /api/library/<int:id>/
- **Description**: Retrieve specific book
- **Response** (200 OK):
  ```json
  {
    "id": 1,
    "title": "string",
    "author": "string",
    "description": "string",
    "isbn": "string",
    "available_copies": 2,
    "total_copies": 5,
    "published_date": "2020-01-01",
    "category": "string"
  }
  ```
- **Permissions**: AllowAny

#### GET /api/library/search/
- **Description**: Search library books
- **Query Parameters**:
  - `q` (required): Search query (title, author, or category)
- **Response**: Same as List endpoint
- **Permissions**: AllowAny

#### GET /api/library/available/
- **Description**: List only available books (available_copies > 0)
- **Response**: Same as List endpoint
- **Permissions**: AllowAny

---

### 5. Canteen (Orders) Routes

#### GET /api/orders/
- **Description**: List user's orders
- **Frontend Route**: `/canteen`
- **Response** (200 OK):
  ```json
  {
    "count": 5,
    "next": null,
    "previous": null,
    "results": [
      {
        "id": 1,
        "user": 1,
        "user_username": "string",
        "item_name": "string",
        "quantity": 2,
        "created_at": "2025-03-01T10:30:00Z"
      }
    ]
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### POST /api/orders/
- **Description**: Create new order
- **Request Body**:
  ```json
  {
    "item_name": "string",
    "quantity": 1
  }
  ```
- **Response** (201 Created):
  ```json
  {
    "id": 1,
    "user": 1,
    "user_username": "string",
    "item_name": "string",
    "quantity": 1,
    "created_at": "2025-03-01T10:30:00Z"
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### GET /api/orders/history/
- **Description**: Get order history (same as list, ordered by date)
- **Frontend Route**: `/order-history`
- **Response**: Same as List endpoint (filtered by user, ordered by -created_at)
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### GET /api/orders/<int:id>/
- **Description**: Retrieve specific order
- **Response** (200 OK):
  ```json
  {
    "id": 1,
    "user": 1,
    "user_username": "string",
    "item_name": "string",
    "quantity": 1,
    "created_at": "2025-03-01T10:30:00Z"
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### PUT /api/orders/<int:id>/
- **Description**: Update entire order (admin only)
- **Request Body**: Same as create
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### PATCH /api/orders/<int:id>/
- **Description**: Partial update order (admin only)
- **Request Body**: Partial data
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### DELETE /api/orders/<int:id>/
- **Description**: Delete order
- **Response** (204 No Content)
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

---

### 6. Pad Request Routes

#### GET /api/pad-requests/
- **Description**: List user's pad requests
- **Frontend Route**: `/pad-request`
- **Response** (200 OK):
  ```json
  {
    "count": 3,
    "next": null,
    "previous": null,
    "results": [
      {
        "id": 1,
        "user": 1,
        "user_username": "string",
        "reason": "string",
        "status": "Pending|Approved|Rejected",
        "date": "2025-03-01"
      }
    ]
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### POST /api/pad-requests/
- **Description**: Create new pad request
- **Request Body**:
  ```json
  {
    "reason": "string"
  }
  ```
- **Response** (201 Created):
  ```json
  {
    "id": 1,
    "user": 1,
    "user_username": "string",
    "reason": "string",
    "status": "Pending",
    "date": "2025-03-01"
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### GET /api/pad-requests/pending/
- **Description**: Get pending pad requests
- **Response**: Same as List endpoint (filtered by status='Pending')
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### GET /api/pad-requests/<int:id>/
- **Description**: Retrieve specific pad request
- **Response** (200 OK):
  ```json
  {
    "id": 1,
    "user": 1,
    "user_username": "string",
    "reason": "string",
    "status": "Pending|Approved|Rejected",
    "date": "2025-03-01"
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### PUT /api/pad-requests/<int:id>/
- **Description**: Update entire pad request (admin/staff)
- **Request Body**:
  ```json
  {
    "reason": "string",
    "status": "Pending|Approved|Rejected"
  }
  ```
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### PATCH /api/pad-requests/<int:id>/
- **Description**: Partial update pad request (admin/staff)
- **Request Body**: Partial data
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

#### DELETE /api/pad-requests/<int:id>/
- **Description**: Delete pad request
- **Response** (204 No Content)
- **Permissions**: IsAuthenticated
- **Auth**: Token or Session

---

### 7. Admin Panel Route

#### GET /api/admin/
- **Description**: Get admin dashboard statistics
- **Frontend Route**: `/admin`
- **Response** (200 OK):
  ```json
  {
    "total_users": 100,
    "total_orders": 250,
    "total_events": 10,
    "total_announcements": 45,
    "total_courses": 15,
    "total_library_books": 500,
    "pending_pad_requests": 12,
    "approved_pad_requests": 35,
    "rejected_pad_requests": 8,
    "available_library_books": 380
  }
  ```
- **Permissions**: IsStaff (admin users only)
- **Auth**: Token or Session
- **Error Response** (403 Forbidden):
  ```json
  {
    "error": "Admin access required"
  }
  ```

---

## Additional Routes (Supporting)

### Users
#### GET /api/users/
- List all users (admin only)

#### GET /api/users/current_user/
- Get current authenticated user

#### Students (alias for non-staff users)
These endpoints provide a filtered view of the `User` model where `is_staff` is `False`.

#### GET /api/students/
- List student users (admins see all, regular users see themselves)

#### GET /api/students/<int:id>/
- Retrieve a specific student (subject to the same filter behavior)

### Courses
#### GET /api/courses/
- List all courses

#### GET /api/courses/<int:id>/
- Get specific course

### Announcements
#### GET /api/announcements/
- List all announcements (ordered by -timestamp)

#### GET /api/announcements/<int:id>/
- Get specific announcement

---

## Authentication

### Token Authentication
All authenticated endpoints require one of:

**Header**:
```
Authorization: Token <token_string>
```

**Query Parameter**:
```
?token=<token_string>
```

---

## Error Responses

### 400 Bad Request
```json
{
  "field_name": ["Error message"]
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

---

## Frontend Integration Guide

1. **Login/Signup**:
   - POST to `/api/login/` or `/api/signup/`
   - Store returned `token` in localStorage: `localStorage.setItem('token', response.token)`
   - Store `isLoggedIn` in localStorage: `localStorage.setItem('isLoggedIn', 'true')`

2. **Authenticated Requests**:
   - Include token header: `Authorization: Token ${token}`
   - Or set it globally in axios/fetch defaults

3. **Logout**:
   - Remove token from localStorage
   - Set `isLoggedIn` to 'false'

---

## API Base URL

- **Development**: `http://localhost:8000/api/`
- **CORS Settings**: Configured for `http://localhost:5173`

---

## Database Models

### User (Django Built-in)
- id, username, email, password, first_name, last_name, is_staff, is_superuser

### Course
- id, name, description

### Event
- id, name, date, time, image

### Announcement
- id, title, description, priority, timestamp

### Library
- id, title, author, description, isbn, available_copies, total_copies, published_date, category

### Order
- id, user (FK), item_name, quantity, created_at

### PadRequest
- id, user (FK), reason, status, date

---

## Testing with curl

### Register User
```bash
curl -X POST http://localhost:8000/api/signup/ \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","email":"user@example.com","password":"secure123","password_confirm":"secure123"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"secure123"}'
```

### Get Dashboard
```bash
curl -X GET http://localhost:8000/api/dashboard/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### List Events
```bash
curl -X GET http://localhost:8000/api/events/
```

### Create Order
```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"item_name":"Lunch Box","quantity":2}'
```
