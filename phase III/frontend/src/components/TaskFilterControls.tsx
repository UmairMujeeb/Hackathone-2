import React from 'react';

interface TaskFilterControlsProps {
  statusFilter: string;
  sortOption: string;
  onStatusChange: (status: string) => void;
  onSortChange: (sort: string) => void;
}

const TaskFilterControls: React.FC<TaskFilterControlsProps> = ({
  statusFilter,
  sortOption,
  onStatusChange,
  onSortChange
}) => {
  return (
    <div className="flex flex-wrap gap-4 mb-6 p-4 bg-gray-50 rounded-lg">
      <div className="flex flex-col">
        <label htmlFor="statusFilter" className="mb-1 text-sm font-medium text-gray-700">
          Status:
        </label>
        <select
          id="statusFilter"
          value={statusFilter}
          onChange={(e) => onStatusChange(e.target.value)}
          className="border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
        >
          <option value="all">All</option>
          <option value="pending">Pending</option>
          <option value="completed">Completed</option>
        </select>
      </div>
      
      <div className="flex flex-col">
        <label htmlFor="sortOption" className="mb-1 text-sm font-medium text-gray-700">
          Sort By:
        </label>
        <select
          id="sortOption"
          value={sortOption}
          onChange={(e) => onSortChange(e.target.value)}
          className="border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
        >
          <option value="created">Newest first</option>
          <option value="created_asc">Oldest first</option>
          <option value="title">Title A-Z</option>
          <option value="title_desc">Title Z-A</option>
          <option value="due_date">Due Date</option>
        </select>
      </div>
    </div>
  );
};

export default TaskFilterControls;