import { createAuthClient } from 'better-auth/client';
import { JWTPlugin } from 'better-auth/plugins';

// Initialize Better Auth client with JWT plugin
export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:8000/api/auth',
  plugins: [
    JWTPlugin({
      secret: process.env.BETTER_AUTH_SECRET || 'your-super-secret-jwt-key-change-in-production',
      expiresIn: '24h', // Token expires in 24 hours
    }),
  ],
});

// Export session management functions
export const { signIn, signUp, signOut, getSession } = authClient;

// Type definitions for session
export type UserSession = {
  user: {
    id: string;
    email: string;
    username: string;
    createdAt: Date;
    updatedAt: Date;
  };
  token: string;
  expiresAt: Date;
};

/**
 * Gets the current user session with token.
 * @returns Promise resolving to session data or null if not authenticated
 */
export const getCurrentSession = async (): Promise<UserSession | null> => {
  try {
    const session = await getSession();
    return session;
  } catch (error) {
    console.error('Error getting session:', error);
    return null;
  }
};

/**
 * Checks if the user is authenticated.
 * @returns Promise resolving to boolean indicating authentication status
 */
export const isAuthenticated = async (): Promise<boolean> => {
  const session = await getCurrentSession();
  return !!session && !isTokenExpired(session.token);
};

/**
 * Checks if a JWT token is expired.
 * @param token - JWT token to check
 * @returns boolean indicating if token is expired
 */
export const isTokenExpired = (token: string): boolean => {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const currentTime = Math.floor(Date.now() / 1000);
    return payload.exp < currentTime;
  } catch (error) {
    console.error('Error checking token expiration:', error);
    return true;
  }
};