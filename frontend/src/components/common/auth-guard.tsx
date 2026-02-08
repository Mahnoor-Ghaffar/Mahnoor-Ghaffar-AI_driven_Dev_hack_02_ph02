'use client';

import { authService } from '@/lib/auth';
import { useRouter } from 'next/navigation';
import { useEffect } from 'react';

interface AuthGuardProps {
  children: React.ReactNode;
  redirectTo?: string;
}

const AuthGuard = ({ children, redirectTo = '/auth/sign-in' }: AuthGuardProps) => {
  const router = useRouter();

  useEffect(() => {
    if (!authService.isAuthenticated()) {
      router.push(redirectTo);
    }
  }, [router, redirectTo]);

  if (!authService.isAuthenticated()) {
    return (
      <div className="container mx-auto px-4 py-8 text-center">
        <h1 className="text-2xl font-bold mb-4">Redirecting...</h1>
        <p>Checking authentication status...</p>
      </div>
    );
  }

  return <>{children}</>;
};

export default AuthGuard;