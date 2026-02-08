import React from 'react';
import { render, screen } from '@testing-library/react';
import DashboardPage from '../../app/dashboard/page';

// Mock next/link
jest.mock('next/link', () => {
  return ({ children, ...props }: any) => {
    return <a {...props}>{children}</a>;
  };
});

// Mock components
jest.mock('../../components/todo/task-list', () => {
  return () => <div data-testid="task-list">Task List Component</div>;
});

jest.mock('../../../components/common/auth-guard', () => {
  return ({ children }: { children: React.ReactNode }) => <div>{children}</div>;
});

describe('DashboardPage', () => {
  it('renders the dashboard page with task list', () => {
    render(<DashboardPage />);

    // Check that the auth guard renders children containing the task list
    expect(screen.getByTestId('task-list')).toBeInTheDocument();
  });
});