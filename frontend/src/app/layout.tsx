import React from 'react';
import Header from '@/components/ui/header';
import Footer from '@/components/ui/footer';
import '@/styles/globals.css';

export const metadata = {
  title: 'Secure Todo App',
  description: 'A secure, multi-user todo application with JWT authentication',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen flex flex-col bg-gradient-to-br from-gray-50 via-white to-gray-100">
        <Header />
        <main className="flex-grow">
          {children}
        </main>
        <Footer />
      </body>
    </html>
  );
}