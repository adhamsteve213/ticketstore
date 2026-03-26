# TicketStore

A professional full-stack ticket booking application built with Django REST Framework and Nuxt.js.

## Features

### Backend (Django)

- Token-based authentication
- MySQL database
- Stripe payment integration
- RESTful API with ViewSets
- User registration and login
- Shopping cart management
- Wishlist functionality
- Order management
- Secure password hashing

### Frontend (Nuxt.js)

- Modern, responsive UI with Tailwind CSS
- 3D animated components
- Shopping cart with localStorage persistence
- Wishlist management
- User authentication
- Checkout with Stripe integration
- Order history
- Product search and filtering
- Pagination

## Setup

### Backend Setup

1. Navigate to the backend directory:

```bash
cd Backend/project
```

2. Install dependencies:

```bash
pip install django djangorestframework mysqlclient django-cors-headers stripe
```

3. Create a `.env` file (copy from `.env.example`):

```bash
cp .env.example .env
```

4. Update the `.env` file with your credentials:

```
MYSQL_DATABASE=ticketstore
MYSQL_USER=root
MYSQL_PASSWORD=your_password
STRIPE_SECRET_KEY=your_stripe_secret_key
STRIPE_PUBLISHABLE_KEY=your_stripe_publishable_key
```

5. Apply migrations:

```bash
python manage.py migrate
```

6. Create a superuser (optional):

```bash
python manage.py createsuperuser
```

7. Run the development server:

```bash
python manage.py runserver
```

The backend will be available at `http://127.0.0.1:8000/api`

### Frontend Setup

1. Navigate to the frontend directory:

```bash
cd frontend
```

2. Install dependencies:

```bash
npm install
```

3. Run the development server:

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

- `POST /api/users/` - Register
- `POST /api/users/login/` - Login
- `POST /api/users/logout/` - Logout
- `GET /api/tickets/` - List tickets
- `GET /api/tickets/:id/` - Get ticket details
- `GET /api/carts/` - Get cart
- `POST /api/carts/` - Create cart
- `GET /api/cart-items/` - List cart items
- `POST /api/cart-items/` - Add to cart
- `GET /api/wishlist/` - Get wishlist
- `POST /api/wishlist/` - Create wishlist
- `GET /api/wishlist-items/` - List wishlist items
- `POST /api/wishlist-items/` - Add to wishlist
- `POST /api/checkout/` - Process checkout
- `GET /api/orders/` - List orders

## Technologies Used

### Backend

- Django 5.2.6
- Django REST Framework
- MySQL (mysqlclient)
- Token Authentication
- Stripe API

### Frontend

- Nuxt.js 4.2.2
- Vue 3.5.26
- Tailwind CSS
- Pinia (State Management)
- Heroicons
- TypeScript

## License

MIT
