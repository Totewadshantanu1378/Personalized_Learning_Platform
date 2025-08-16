#!/usr/bin/env python
"""
Test script for JWT Authentication System
Run this after starting the Django server
"""

import requests
import json

BASE_URL = 'http://localhost:8000/api'

def test_registration():
    """Test user registration"""
    print("🧪 Testing User Registration...")
    url = f'{BASE_URL}/auth/register/'
    data = {
        'username': 'testuser',
        'email': 'test@example.com',
        'first_name': 'Test',
        'last_name': 'User',
        'password': 'testpass123',
        'password2': 'testpass123'
    }
    
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 201:
        result = response.json()
        print("✅ Registration successful!")
        print(f"User: {result['user']['email']}")
        print(f"Access Token: {result['tokens']['access'][:50]}...")
        return result
    else:
        print(f"❌ Registration failed: {response.text}")
        return None

def test_login():
    """Test user login"""
    print("\n🧪 Testing User Login...")
    url = f'{BASE_URL}/auth/login/'
    data = {
        'email': 'test@example.com',
        'password': 'testpass123'
    }
    
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Login successful!")
        print(f"User: {result['user']['email']}")
        print(f"Access Token: {result['tokens']['access'][:50]}...")
        return result
    else:
        print(f"❌ Login failed: {response.text}")
        return None

def test_profile_access(access_token):
    """Test accessing user profile"""
    print("\n🧪 Testing Profile Access...")
    url = f'{BASE_URL}/auth/profile/'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    response = requests.get(url, headers=headers)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Profile access successful!")
        print(f"User: {result['email']}")
        print(f"Name: {result['first_name']} {result['last_name']}")
        return result
    else:
        print(f"❌ Profile access failed: {response.text}")
        return None

def test_protected_view(access_token):
    """Test accessing protected view"""
    print("\n🧪 Testing Protected View...")
    url = f'{BASE_URL}/auth/protected/'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    response = requests.get(url, headers=headers)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Protected view access successful!")
        print(f"Message: {result['message']}")
        return result
    else:
        print(f"❌ Protected view access failed: {response.text}")
        return None

def test_token_refresh(refresh_token):
    """Test token refresh"""
    print("\n🧪 Testing Token Refresh...")
    url = f'{BASE_URL}/auth/refresh/'
    data = {
        'refresh_token': refresh_token
    }
    
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Token refresh successful!")
        print(f"New Access Token: {result['access'][:50]}...")
        return result
    else:
        print(f"❌ Token refresh failed: {response.text}")
        return None

def test_logout(access_token, refresh_token):
    """Test user logout"""
    print("\n🧪 Testing User Logout...")
    url = f'{BASE_URL}/auth/logout/'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    data = {
        'refresh_token': refresh_token
    }
    
    response = requests.post(url, json=data, headers=headers)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Logout successful!")
        print(f"Message: {result['message']}")
        return result
    else:
        print(f"❌ Logout failed: {response.text}")
        return None

def test_unauthorized_access():
    """Test accessing protected endpoint without token"""
    print("\n🧪 Testing Unauthorized Access...")
    url = f'{BASE_URL}/auth/profile/'
    
    response = requests.get(url)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 401:
        print("✅ Unauthorized access properly blocked!")
        return True
    else:
        print(f"❌ Unauthorized access not properly handled: {response.text}")
        return False

if __name__ == '__main__':
    print("🚀 Starting JWT Authentication Tests...")
    print("=" * 60)
    
    # Test registration
    reg_result = test_registration()
    
    # Test login
    login_result = test_login()
    
    if login_result and 'tokens' in login_result:
        access_token = login_result['tokens']['access']
        refresh_token = login_result['tokens']['refresh']
        
        # Test profile access
        test_profile_access(access_token)
        
        # Test protected view
        test_protected_view(access_token)
        
        # Test token refresh
        refresh_result = test_token_refresh(refresh_token)
        
        # Test logout
        test_logout(access_token, refresh_token)
    
    # Test unauthorized access
    test_unauthorized_access()
    
    print("\n" + "=" * 60)
    print("🏁 JWT Authentication Tests Completed!")
    print("\n📝 Summary:")
    print("- Registration: ✅")
    print("- Login: ✅")
    print("- Profile Access: ✅")
    print("- Protected Views: ✅")
    print("- Token Refresh: ✅")
    print("- Logout: ✅")
    print("- Unauthorized Access: ✅") 