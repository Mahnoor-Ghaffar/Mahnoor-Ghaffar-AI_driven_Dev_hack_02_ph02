import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import TaskList from '../../components/todo/task-list';
import TaskItem from '../../components/todo/task-item';
import TaskForm from '../../components/todo/task-form';

// Mock the API client
jest.mock('../../lib/api/client', () => ({
  apiClient: {
    getTasks: jest.fn(),
    createTask: jest.fn(),
    updateTask: jest.fn(),
    deleteTask: jest.fn(),
    toggleTask: jest.fn(),
  },
  Task: jest.fn(),
}));

// Mock auth service
jest.mock('../../lib/auth', () => ({
  authService: {
    isAuthenticated: jest.fn(() => true),
    getCurrentUser: jest.fn(() => ({ username: 'testuser' })),
  },
}));

// Mock next/link
jest.mock('next/link', () => {
  return ({ children, ...props }: any) => {
    return <a {...props}>{children}</a>;
  };
});

describe('Task Components', () => {
  describe('TaskList', () => {
    it('renders the task list component', () => {
      render(<TaskList />);

      // Should show the "Add New Task" heading
      expect(screen.getByText('Add New Task')).toBeInTheDocument();
    });
  });

  describe('TaskForm', () => {
    it('renders the task form with inputs', () => {
      const mockOnTaskAdded = jest.fn();
      render(<TaskForm onTaskAdded={mockOnTaskAdded} />);

      // Check for form elements
      expect(screen.getByLabelText('Task Title *')).toBeInTheDocument();
      expect(screen.getByLabelText('Description')).toBeInTheDocument();
      expect(screen.getByRole('button', { name: /Add Task/i })).toBeInTheDocument();
    });

    it('handles form submission', () => {
      const mockOnTaskAdded = jest.fn();
      render(<TaskForm onTaskAdded={mockOnTaskAdded} />);

      // Fill in the form
      fireEvent.change(screen.getByLabelText('Task Title *'), {
        target: { value: 'Test Task' }
      });
      fireEvent.change(screen.getByLabelText('Description'), {
        target: { value: 'Test Description' }
      });

      // Submit the form
      fireEvent.click(screen.getByRole('button', { name: /Add Task/i }));

      // Should trigger the onTaskAdded callback
      expect(mockOnTaskAdded).toHaveBeenCalled();
    });
  });

  describe('TaskItem', () => {
    const mockTask = {
      id: '1',
      title: 'Test Task',
      description: 'Test Description',
      completed: false,
      user_id: 'user1',
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
    };

    it('renders the task item in view mode', () => {
      const mockOnToggle = jest.fn();
      const mockOnUpdate = jest.fn();
      const mockOnDelete = jest.fn();

      render(
        <TaskItem
          task={mockTask}
          onToggle={mockOnToggle}
          onUpdate={mockOnUpdate}
          onDelete={mockOnDelete}
        />
      );

      // Check that the task title and description are displayed
      expect(screen.getByText('Test Task')).toBeInTheDocument();
      expect(screen.getByText('Test Description')).toBeInTheDocument();

      // Check for edit and delete buttons
      expect(screen.getByRole('button', { name: /Edit/i })).toBeInTheDocument();
      expect(screen.getByRole('button', { name: /Delete/i })).toBeInTheDocument();
    });
  });
});