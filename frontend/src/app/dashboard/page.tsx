'use client';

import React from 'react';
import TaskList from '@/components/todo/task-list';
import AuthGuard from '@/components/common/auth-guard';

const DashboardPage = () => {
  return (
    <AuthGuard redirectTo="/auth/sign-in">
      <TaskList />
    </AuthGuard>
  );
};

export default DashboardPage;