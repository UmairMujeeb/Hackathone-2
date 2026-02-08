'use client';

import { useSession } from 'next-auth/react';
import { useEffect } from 'react';
import { useRouter } from 'next/navigation';

export default function TasksPage() {
  const { data: session, status } = useSession();
  const router = useRouter();

  // The middleware will handle authentication, but we can still show a loading state
  if (status === 'loading') {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-2xl font-semibold text-gray-700">Loading...</div>
      </div>
    );
  }

  // If there's no session, the middleware should redirect, but we handle it as backup
  if (!session) {
    router.push('/');
    return null;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-900">Tasks</h1>
          <div className="flex items-center space-x-4">
            <span className="text-gray-700">Welcome back, {session.user?.name || session.user?.email}!</span>
          </div>
        </div>
      </header>
      <main className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <h2 className="text-lg leading-6 font-medium text-gray-900 mb-4">Your Tasks</h2>
            <p className="text-gray-600">This is where your tasks will be displayed.</p>
          </div>
        </div>
      </main>
    </div>
  );
}