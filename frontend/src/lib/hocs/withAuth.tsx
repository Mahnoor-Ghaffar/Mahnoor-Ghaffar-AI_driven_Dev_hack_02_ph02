'use client';

import { usePathname, useRouter } from 'next/navigation';
import { useAuth } from '../hooks/useAuth';
import { useEffect } from 'react';
import { ReactNode } from 'react';

interface WithAuthProps {
  children: ReactNode;
}

const withAuth = (WrappedComponent: React.ComponentType<any>) => {
  const AuthenticatedComponent = (props: any) => {
    const { isAuthenticated, isLoading } = useAuth();
    const router = useRouter();
    const pathname = usePathname();

    useEffect(() => {
      if (!isLoading && !isAuthenticated) {
        // Store the attempted route for redirect after login
        localStorage.setItem('redirectAfterLogin', pathname);
        router.push('/auth/signin');
      }
    }, [isAuthenticated, isLoading, router, pathname]);

    if (isLoading || !isAuthenticated) {
      // Show loading state while checking auth status or redirecting
      return (
        <div className="flex items-center justify-center min-h-screen">
          <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-blue-500"></div>
        </div>
      );
    }

    return <WrappedComponent {...props} />;
  };

  return AuthenticatedComponent;
};

export { withAuth };