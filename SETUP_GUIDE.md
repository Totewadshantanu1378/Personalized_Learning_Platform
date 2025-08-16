# 🚀 JWT Authentication Setup Guide

## 📋 Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

## 🔧 Backend Setup (Django)

### 1. Install Python Dependencies
```bash
cd backend
pip install -r requirement.txt
```

### 2. Additional Backend Libraries (if not in requirements.txt)
```bash
pip install djangorestframework-simplejwt
pip install django-cors-headers
pip install Pillow  # for image handling
```

### 3. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 5. Run Backend Server
```bash
python manage.py runserver
```

## 🎨 Frontend Setup (React)

### 1. Install Node Dependencies
```bash
cd frontend/ui
npm install
```

### 2. Required Frontend Libraries
```bash
npm install react-router-dom
npm install @tailwindcss/forms
npm install @headlessui/react
npm install axios  # optional, for better HTTP requests
```

### 3. Run Frontend Development Server
```bash
npm run dev
```

## 📦 Complete Library List

### Backend (Python)
```
Django>=4.2
djangorestframework>=3.14.0
djangorestframework-simplejwt>=5.2.2
django-cors-headers>=4.0.0
Pillow>=10.0.0
python-dotenv>=1.0.0
```

### Frontend (JavaScript)
```json
{
  "react": "^18.0.0",
  "react-dom": "^18.0.0",
  "react-router-dom": "^6.0.0",
  "@tailwindcss/forms": "^0.5.0",
  "@headlessui/react": "^1.7.0",
  "axios": "^1.0.0"
}
```

## 🔐 JWT Configuration

### Backend Settings (already configured)
- Access token lifetime: 60 minutes
- Refresh token lifetime: 1 day
- Algorithm: HS256
- Token type: Bearer

### Frontend Features
- Automatic token refresh
- LocalStorage token storage
- Protected routes
- Authentication context

## 🚀 Quick Start

1. **Start Backend:**
   ```bash
   cd backend
   python manage.py runserver
   ```

2. **Start Frontend:**
   ```bash
   cd frontend/ui
   npm run dev
   ```

3. **Access the Application:**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000/api

## 📝 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/profile/` - Get user profile
- `PUT /api/auth/profile/` - Update user profile
- `POST /api/auth/refresh/` - Refresh access token

### Example Usage
```javascript
// Login
const result = await login(email, password);

// Register
const result = await register({
  username: 'john_doe',
  email: 'john@example.com',
  first_name: 'John',
  last_name: 'Doe',
  password: 'password123',
  password2: 'password123'
});
```

## 🔧 Troubleshooting

### Common Issues

1. **CORS Errors:**
   - Ensure `django-cors-headers` is installed
   - Check CORS settings in `settings.py`

2. **Token Issues:**
   - Clear localStorage: `localStorage.clear()`
   - Check token expiration settings

3. **Database Issues:**
   - Run migrations: `python manage.py migrate`
   - Check database connection

4. **Frontend Build Issues:**
   - Clear node_modules: `rm -rf node_modules && npm install`
   - Check Node.js version compatibility

## 📱 Features Implemented

- ✅ JWT Authentication
- ✅ User Registration/Login
- ✅ Protected Routes
- ✅ Token Refresh
- ✅ User Profile Management
- ✅ Responsive Design
- ✅ Error Handling
- ✅ Loading States

## 🎯 Next Steps

1. Add email verification
2. Implement password reset
3. Add social authentication
4. Create user roles/permissions
5. Add API rate limiting
6. Implement logging

## 📞 Support

If you encounter any issues:
1. Check the console for error messages
2. Verify all dependencies are installed
3. Ensure both servers are running
4. Check network connectivity between frontend and backend 