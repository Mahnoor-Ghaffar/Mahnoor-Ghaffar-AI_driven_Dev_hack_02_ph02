import { NextRequest, NextResponse } from 'next/server';

export function middleware(request: NextRequest) {
  // For JWT-based auth, we can check for the presence of an Authorization header
  // In a real-world scenario, we'd validate the JWT token here

  // Allow public routes
  if (request.nextUrl.pathname.startsWith('/auth') ||
      request.nextUrl.pathname === '/' ||
      request.nextUrl.pathname === '/api/auth') {
    return NextResponse.next();
  }

  // For protected routes, check if there's an Authorization header
  const authToken = request.headers.get('authorization');

  // This is a simplified check - in practice, you'd validate the JWT token
  if (request.nextUrl.pathname.startsWith('/dashboard') && !authToken) {
    // Redirect to sign-in if no auth token is present
    return NextResponse.redirect(new URL('/auth/sign-in', request.url));
  }

  return NextResponse.next();
}

// Routes that should be protected
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico|auth.*).*)',
  ],
};