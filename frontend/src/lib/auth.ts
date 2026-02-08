// Frontend authentication utilities for the Todo App

export interface User {
  id: string;
  email: string;
  username: string;
}

export interface AuthResponse {
  success: boolean;
  user: User;
  token: string;
  refresh_token?: string;
  token_type?: string;
}

export interface ErrorResponse {
  error: string;
  details?: string[];
}

export const AUTH_ENDPOINTS = {
  SIGNUP: '/api/auth/signup',
  LOGIN: '/api/auth/signin',
};

class AuthService {
  private baseUrl: string;

  constructor() {
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
  }

  // Store token in localStorage
  private setToken(token: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem('todo_app_token', token);
    }
  }

  // Get token from localStorage
  private getToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('todo_app_token');
    }
    return null;
  }

  // Remove token from localStorage
  private removeToken(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('todo_app_token');
    }
  }

  // Check if user is authenticated
  isAuthenticated(): boolean {
    return this.getToken() !== null;
  }

  // Get user info from token (decode JWT)
  getCurrentUser(): User | null {
    const token = this.getToken();
    if (!token) return null;

    try {
      // Decode JWT token to get user info
      const payload = token.split('.')[1];
      const decodedPayload = atob(payload);
      const userData = JSON.parse(decodedPayload);

      return {
        id: userData.sub,
        email: userData.email || '',
        username: userData.username || ''
      };
    } catch (error) {
      console.error('Error decoding token:', error);
      return null;
    }
  }

  // Sign up a new user
  async signUp(email: string, username: string, password: string): Promise<AuthResponse> {
    const response = await fetch(`${this.baseUrl}${AUTH_ENDPOINTS.SIGNUP}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, username, password }),
    });

    let data;
    try {
      data = await response.json();
    } catch (error) {
      // If response is not JSON, create a generic error
      throw new Error(`Sign up failed: ${response.status} ${response.statusText}`);
    }

    if (!response.ok) {
      throw new Error(data.error || `Sign up failed: ${response.status} ${response.statusText}`);
    }

    // Store the token
    this.setToken(data.token);

    return data;
  }

  // Log in a user
  async signIn(email: string, password: string): Promise<AuthResponse> {
    const response = await fetch(`${this.baseUrl}${AUTH_ENDPOINTS.LOGIN}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, password }),
    });

    let data;
    try {
      data = await response.json();
    } catch (error) {
      // If response is not JSON, create a generic error
      throw new Error(`Sign in failed: ${response.status} ${response.statusText}`);
    }

    if (!response.ok) {
      throw new Error(data.error || `Sign in failed: ${response.status} ${response.statusText}`);
    }

    // Store the token
    this.setToken(data.token);

    return data;
  }

  // Log out the user
  async signOut(): Promise<void> {
    this.removeToken();
    this.removeRefreshToken();
  }

  // Get auth headers with token
  getAuthHeaders(): Record<string, string> {
    const token = this.getToken();
    return {
      'Content-Type': 'application/json',
      ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
    };
  }

  // Refresh the access token using the refresh token
  async refreshToken(): Promise<AuthResponse> {
    const refreshToken = this.getRefreshToken();
    if (!refreshToken) {
      throw new Error('No refresh token available');
    }

    const response = await fetch(`${this.baseUrl}/api/auth/refresh`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ refresh_token: refreshToken }),
    });

    let data;
    try {
      data = await response.json();
    } catch (error) {
      // If response is not JSON, create a generic error
      this.signOut(); // Clear tokens if refresh fails
      throw new Error(`Token refresh failed: ${response.status} ${response.statusText}`);
    }

    if (!response.ok) {
      this.signOut(); // Clear tokens if refresh fails
      throw new Error(data.error || `Token refresh failed: ${response.status} ${response.statusText}`);
    }

    // Update both tokens
    this.setToken(data.token);
    if (data.refresh_token) {
      this.setRefreshToken(data.refresh_token);
    }

    return data;
  }

  // Store refresh token in localStorage
  private setRefreshToken(token: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem('todo_app_refresh_token', token);
    }
  }

  // Get refresh token from localStorage
  private getRefreshToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('todo_app_refresh_token');
    }
    return null;
  }

  // Remove refresh token from localStorage
  private removeRefreshToken(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('todo_app_refresh_token');
    }
  }

  // Get both tokens
  getTokens(): { token: string | null; refreshToken: string | null } {
    return {
      token: this.getToken(),
      refreshToken: this.getRefreshToken(),
    };
  }
}

export const authService = new AuthService();