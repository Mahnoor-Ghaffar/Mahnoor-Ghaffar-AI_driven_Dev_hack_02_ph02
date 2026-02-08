import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import SignInForm from '../components/auth/sign-in-form';
import SignUpForm from '../components/auth/sign-up-form';

// Mock next/navigation
jest.mock('next/navigation', () => ({
  useRouter: () => ({
    push: jest.fn(),
  }),
}));

// Mock the auth service
jest.mock('../../lib/auth', () => ({
  authService: {
    signIn: jest.fn(),
    signUp: jest.fn(),
  },
}));

describe('Auth Components', () => {
  describe('SignInForm', () => {
    it('renders the sign in form with inputs', () => {
      render(<SignInForm />);

      // Check for form elements
      expect(screen.getByLabelText('Email Address')).toBeInTheDocument();
      expect(screen.getByLabelText('Password')).toBeInTheDocument();
      expect(screen.getByRole('button', { name: /Sign In/i })).toBeInTheDocument();

      // Check for sign up link
      expect(screen.getByText('Sign up for free')).toBeInTheDocument();
    });

    it('handles sign in form submission', async () => {
      const mockSignIn = jest.fn().mockResolvedValue({});

      // Mock the authService.signIn function
      const authModule = require('../../lib/auth');
      authModule.authService.signIn = mockSignIn;

      render(<SignInForm />);

      // Fill in the form
      fireEvent.change(screen.getByLabelText('Email Address'), {
        target: { value: 'test@example.com' }
      });
      fireEvent.change(screen.getByLabelText('Password'), {
        target: { value: 'password123' }
      });

      // Submit the form
      fireEvent.click(screen.getByRole('button', { name: /Sign In/i }));

      // Should trigger the sign in function
      expect(mockSignIn).toHaveBeenCalledWith('test@example.com', 'password123');
    });
  });

  describe('SignUpForm', () => {
    it('renders the sign up form with inputs', () => {
      render(<SignUpForm />);

      // Check for form elements
      expect(screen.getByLabelText('Email Address')).toBeInTheDocument();
      expect(screen.getByLabelText('Username')).toBeInTheDocument();
      expect(screen.getByLabelText('Password')).toBeInTheDocument();
      expect(screen.getByRole('button', { name: /Sign Up/i })).toBeInTheDocument();

      // Check for sign in link
      expect(screen.getByText('Sign in to your account')).toBeInTheDocument();
    });

    it('handles sign up form submission', async () => {
      const mockSignUp = jest.fn().mockResolvedValue({});

      // Mock the authService.signUp function
      const authModule = require('../../lib/auth');
      authModule.authService.signUp = mockSignUp;

      render(<SignUpForm />);

      // Fill in the form
      fireEvent.change(screen.getByLabelText('Email Address'), {
        target: { value: 'test@example.com' }
      });
      fireEvent.change(screen.getByLabelText('Username'), {
        target: { value: 'testuser' }
      });
      fireEvent.change(screen.getByLabelText('Password'), {
        target: { value: 'password123' }
      });

      // Submit the form
      fireEvent.click(screen.getByRole('button', { name: /Sign Up/i }));

      // Should trigger the sign up function
      expect(mockSignUp).toHaveBeenCalledWith('test@example.com', 'testuser', 'password123');
    });
  });
});