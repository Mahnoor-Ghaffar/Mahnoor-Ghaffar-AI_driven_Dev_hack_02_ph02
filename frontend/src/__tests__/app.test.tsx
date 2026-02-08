import React from 'react';
import { render, screen } from '@testing-library/react';
import HomePage from '../app/page';

// Mock next/link
jest.mock('next/link', () => {
  return ({ children, ...props }: any) => {
    return <a {...props}>{children}</a>;
  };
});

describe('HomePage', () => {
  it('renders the homepage with correct elements', () => {
    render(<HomePage />);

    // Check for main heading
    expect(screen.getByText('Secure Todo App')).toBeInTheDocument();

    // Check for CTA buttons
    expect(screen.getByText('Get Started')).toBeInTheDocument();
    expect(screen.getByText('Sign In')).toBeInTheDocument();

    // Check for feature section
    expect(screen.getByText('Powerful Features')).toBeInTheDocument();
    expect(screen.getByText('Secure Authentication')).toBeInTheDocument();
    expect(screen.getByText('Task Management')).toBeInTheDocument();
    expect(screen.getByText('Privacy Focused')).toBeInTheDocument();
  });
});