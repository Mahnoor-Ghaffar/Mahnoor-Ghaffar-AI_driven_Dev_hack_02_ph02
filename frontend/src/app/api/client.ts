import { getSession } from '@/lib/auth/better-auth-config';

/**
 * API client for making authenticated requests to the backend API.
 */
class ApiClient {
  private baseUrl: string;

  constructor() {
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';
  }

  /**
   * Makes an authenticated request to the API.
   *
   * @param endpoint - The API endpoint to call
   * @param options - Additional fetch options
   * @returns Promise resolving to the response data
   */
  async authenticatedRequest<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    // Get the current session token
    const session = await getSession();

    if (!session?.token) {
      throw new Error('No authentication token available');
    }

    const url = `${this.baseUrl}${endpoint}`;

    const headers = {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${session.token}`,
      ...options.headers,
    };

    const response = await fetch(url, {
      ...options,
      headers,
    });

    if (!response.ok) {
      if (response.status === 401) {
        // Token might be expired, throw error to be handled by calling component
        throw new Error('Authentication required');
      }
      if (response.status === 403) {
        throw new Error('Forbidden: Insufficient permissions');
      }

      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.message || `API request failed: ${response.statusText}`);
    }

    // For DELETE requests, there might not be a response body
    if (response.status === 204) {
      return undefined as T;
    }

    return response.json();
  }

  /**
   * Makes a public request to the API (without authentication).
   *
   * @param endpoint - The API endpoint to call
   * @param options - Additional fetch options
   * @returns Promise resolving to the response data
   */
  async publicRequest<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;

    const headers = {
      'Content-Type': 'application/json',
      ...options.headers,
    };

    const response = await fetch(url, {
      ...options,
      headers,
    });

    if (!response.ok) {
      if (response.status === 401 || response.status === 403) {
        throw new Error('Unauthorized access');
      }

      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.message || `API request failed: ${response.statusText}`);
    }

    // For DELETE requests, there might not be a response body
    if (response.status === 204) {
      return undefined as T;
    }

    return response.json();
  }

  // Convenience methods for common operations
  get<T>(endpoint: string): Promise<T> {
    return this.authenticatedRequest<T>(endpoint, { method: 'GET' });
  }

  post<T>(endpoint: string, data?: any): Promise<T> {
    return this.authenticatedRequest<T>(endpoint, {
      method: 'POST',
      body: data ? JSON.stringify(data) : undefined,
    });
  }

  put<T>(endpoint: string, data: any): Promise<T> {
    return this.authenticatedRequest<T>(endpoint, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  }

  patch<T>(endpoint: string, data: any): Promise<T> {
    return this.authenticatedRequest<T>(endpoint, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  delete<T>(endpoint: string): Promise<T> {
    return this.authenticatedRequest<T>(endpoint, {
      method: 'DELETE',
    });
  }

  // Public methods for authentication endpoints
  publicGet<T>(endpoint: string): Promise<T> {
    return this.publicRequest<T>(endpoint, { method: 'GET' });
  }

  publicPost<T>(endpoint: string, data?: any): Promise<T> {
    return this.publicRequest<T>(endpoint, {
      method: 'POST',
      body: data ? JSON.stringify(data) : undefined,
    });
  }
}

export const apiClient = new ApiClient();