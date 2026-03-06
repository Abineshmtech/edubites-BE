# Quick API Reference Card

> All responses are wrapped in an envelope with `success`, `message`, and `data` keys. Errors use `success: false` and `data` holds details.


## Base URL
```
http://localhost:8000/api/
```

---

## Authentication Endpoints

```
POST /login/                     → Login (returns token)
POST /signup/                    → Register (returns token)
```

**Headers for authenticated requests**:
```
Authorization: Token YOUR_TOKEN_HERE
```

---

## User Routes

```
GET    /users/                   → List users (admin)
GET    /users/<int:id>/          → Get user
POST   /users/                   → Create user (admin)
GET    /users/current_user/      → Get authenticated user

GET    /students/                → List students (non-staff users; admin sees all)
GET    /students/<int:id>/       → Get student (same access rules)

## Checkout & Payment [AUTH REQUIRED]

```
POST   /checkout/                → Create order from cart (calculates total and sets status)
```
```

---

## Events Routes

```
GET    /events/                  → List events (paginated)
GET    /events/<int:id>/         → Get event
```

---

## Library Routes

```
GET    /library/                 → List books (paginated)
GET    /library/<int:id>/        → Get book
GET    /library/search/?q=query  → Search books
GET    /library/available/       → List available books
```

---

## Courses Routes

```
GET    /courses/                 → List courses
GET    /courses/<int:id>/        → Get course
```

---

## Announcements Routes

```
GET    /announcements/           → List announcements
GET    /announcements/<int:id>/  → Get announcement
```

---

## Orders (Canteen) Routes [AUTH REQUIRED]

```
GET    /orders/                  → List my orders
POST   /orders/                  → Create order
GET    /orders/<int:id>/         → Get order
PUT    /orders/<int:id>/         → Update order
PATCH  /orders/<int:id>/         → Partial update order
DELETE /orders/<int:id>/         → Delete order
GET    /orders/history/          → Order history
```

**Create Order Body**:
```json
{
  "item_name": "string",
  "quantity": 1
}
```

---

## Pad Requests Routes [AUTH REQUIRED]

```
GET    /pad-requests/            → List my requests
POST   /pad-requests/            → Create request
GET    /pad-requests/<int:id>/   → Get request
PUT    /pad-requests/<int:id>/   → Update request
PATCH  /pad-requests/<int:id>/   → Partial update request
DELETE /pad-requests/<int:id>/   → Delete request
GET    /pad-requests/pending/    → List pending requests
```

**Create Request Body**:
```json
{
  "reason": "string"
}
```

---

## Dashboard Routes [AUTH REQUIRED]

```
GET    /dashboard/               → Get dashboard summary
```

**Response**:
```json
{
  "success": true,
  "message": "Dashboard data",
  "data": {
    "user": {...},
    "orders": 5,
    "pad_requests": 2,
    "pending_requests": 1,
    "events": 10,
    "recent_announcements": [...]
  }
}
```

---

## Admin Routes [STAFF REQUIRED]

```
GET    /admin/                   → Get admin statistics
```

**Response**:
```json
{
  "total_users": 100,
  "total_orders": 250,
  "total_events": 10,
  "pending_pad_requests": 12,
  ...more stats
}
```

---

## HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | Success (GET, PUT, PATCH) |
| 201 | Created (POST) |
| 204 | No Content (DELETE) |
| 400 | Bad Request (validation error) |
| 401 | Unauthorized (missing/invalid token) |
| 403 | Forbidden (insufficient permissions) |
| 404 | Not Found |

---

## Error Response Format

```json
{
  "field_name": ["Error message"],
  "detail": "Error description"
}
```

---

## Common Request Headers

```
Content-Type: application/json
Authorization: Token YOUR_TOKEN_HERE
```

---

## Frontend Login Flow

```javascript
// 1. Signup
POST /api/signup/
Body: { username, email, password, password_confirm }
Response: { user, token }

// 2. Store token
localStorage.setItem('token', token)
localStorage.setItem('isLoggedIn', 'true')

// 3. All future requests
Header: Authorization: Token ${token}
```

---

## Pagination

List endpoints support pagination:
```
GET /api/events/?page=1
GET /api/library/?page=2&limit=50
```

Default: 20 items per page

---

## Search & Filter

```
GET /api/library/search/?q=python       → Search for 'python'
GET /api/library/available/             → Only available books
GET /api/pad-requests/pending/          → Only pending requests
GET /api/orders/history/                → Order history (by date)
```

---

## Useful curl Commands

### Login
```bash
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"pass"}'
```

### Dashboard (with token)
```bash
curl -X GET http://localhost:8000/api/dashboard/ \
  -H "Authorization: Token abc123xyz"
```

### Create Order
```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Token abc123xyz" \
  -H "Content-Type: application/json" \
  -d '{"item_name":"Lunch","quantity":2}'
```

### List Events
```bash
curl -X GET http://localhost:8000/api/events/
```

### Search Books
```bash
curl -X GET 'http://localhost:8000/api/library/search/?q=python'
```

---

## Route Mapping Quick Reference

| Frontend Route | API Endpoint | Auth |
|---|---|---|
| /login | POST /api/login/ | ✗ |
| /signup | POST /api/signup/ | ✗ |
| / | GET /api/dashboard/ | ✓ |
| /events | GET /api/events/ | ✗ |
| /library | GET /api/library/ | ✗ |
| /canteen | GET/POST /api/orders/ | ✓ |
| /order-history | GET /api/orders/history/ | ✓ |
| /pad-request | GET/POST /api/pad-requests/ | ✓ |
| /admin | GET /api/admin/ | ✓ STAFF |

---

## Important Notes

1. ✅ All routes prefixed with `/api/`
2. ✅ No spelling changes to routes
3. ✅ Token returned in login/signup response
4. ✅ Users filtered to their own data (orders, requests)
5. ✅ All list endpoints paginated (20 items/page)
6. ✅ Read-only endpoints require no auth
7. ✅ Protected endpoints require valid token
8. ✅ Admin endpoints require staff=true
9. ✅ CORS enabled for localhost:5173
10. ✅ MySQL database already configured

---

**API Ready for Frontend Integration! 🚀**
