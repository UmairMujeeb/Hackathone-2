'use client';

import { Suspense } from 'react';
import TaskListPageContent from './TaskListPageContent';

export default function TaskListPageWrapper() {
  return (
    <Suspense fallback={<div>Loading tasks...</div>}>
      <TaskListPageContent />
    </Suspense>
  );
}