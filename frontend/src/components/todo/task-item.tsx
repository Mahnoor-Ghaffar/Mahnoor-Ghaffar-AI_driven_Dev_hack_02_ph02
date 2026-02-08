import React, { useState } from 'react';
import { Task, UpdateTaskData, apiClient } from '@/lib/api-client';

interface TaskItemProps {
  task: Task;
  onToggle: () => void;
  onUpdate: (updatedTask: Task) => void;
  onDelete: (taskId: string) => void;
}

const TaskItem = ({ task, onToggle, onUpdate, onDelete }: TaskItemProps) => {
  const [isEditing, setIsEditing] = useState(false);
  const [title, setTitle] = useState(task.title);
  const [description, setDescription] = useState(task.description || '');

  const handleSave = async () => {
    try {
      const updateData: UpdateTaskData = {
        title,
        description: description || undefined,
      };

      const updatedTask = await apiClient.updateTask(task.id, updateData);
      onUpdate(updatedTask);
      setIsEditing(false);
    } catch (error) {
      console.error('Failed to update task:', error);
    }
  };

  const handleCancel = () => {
    setTitle(task.title);
    setDescription(task.description || '');
    setIsEditing(false);
  };

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      try {
        await apiClient.deleteTask(task.id);
        onDelete(task.id);
      } catch (error) {
        console.error('Failed to delete task:', error);
      }
    }
  };

  return (
    <div className={`rounded-xl p-4 sm:p-5 shadow-sm transition-all duration-200 hover:shadow-md border ${
      task.completed
        ? 'bg-gradient-to-r from-green-50 to-emerald-50 border-green-200'
        : 'bg-white border-gray-200'
    }`}>
      {isEditing ? (
        <div className="space-y-4 animate-fade-in">
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full border-2 border-gray-200 rounded-lg p-3 text-base focus:border-blue-500 focus:outline-none transition-colors"
            placeholder="Task title"
          />
          <textarea
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full border-2 border-gray-200 rounded-lg p-3 text-base focus:border-blue-500 focus:outline-none transition-colors resize-none"
            placeholder="Task description (optional)"
            rows={3}
          />
          <div className="flex flex-wrap gap-2">
            <button
              onClick={handleSave}
              className="px-3 py-2 sm:px-4 sm:py-2 bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-lg hover:from-blue-600 hover:to-blue-700 text-sm md:text-base font-medium transition-all duration-200 shadow-sm hover:shadow-md"
            >
              Save
            </button>
            <button
              onClick={handleCancel}
              className="px-3 py-2 sm:px-4 sm:py-2 bg-gradient-to-r from-gray-500 to-gray-600 text-white rounded-lg hover:from-gray-600 hover:to-gray-700 text-sm md:text-base font-medium transition-all duration-200 shadow-sm hover:shadow-md"
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <div className="flex flex-col space-y-4">
          <div className="flex flex-col sm:flex-row sm:items-start gap-3 sm:gap-4">
            <div className="flex-shrink-0 pt-0.5 sm:pt-1">
              <input
                type="checkbox"
                checked={task.completed}
                onChange={onToggle}
                className="h-5 w-5 text-blue-600 rounded focus:ring-blue-500 border-gray-300 cursor-pointer"
                aria-label={`Mark task "${task.title}" as ${task.completed ? 'incomplete' : 'complete'}`}
              />
            </div>
            <div className="flex-1 min-w-0">
              <h3 className={`text-base md:text-lg font-medium break-words ${
                task.completed
                  ? 'line-through text-gray-500'
                  : 'text-gray-800'
              }`}>
                {task.title}
              </h3>
              {task.description && (
                <p className={`break-words text-sm md:text-base ${
                  task.completed
                    ? 'line-through text-gray-500'
                    : 'text-gray-600'
                } mt-2`}>
                  {task.description}
                </p>
              )}
              <div className="flex items-center gap-2 text-xs text-gray-400 mt-2 sm:mt-3">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <span>
                  Created: {new Date(task.created_at).toLocaleDateString()}
                  {task.updated_at !== task.created_at && (
                    <span>, Updated: {new Date(task.updated_at).toLocaleDateString()}</span>
                  )}
                </span>
              </div>
            </div>
          </div>
          <div className="flex justify-end gap-2">
            <button
              onClick={() => setIsEditing(true)}
              className="px-2.5 py-1.5 sm:px-3 sm:py-1.5 bg-gradient-to-r from-yellow-500 to-yellow-600 text-white rounded-lg hover:from-yellow-600 hover:to-yellow-700 text-xs sm:text-sm font-medium transition-all duration-200 shadow-sm hover:shadow-md"
              aria-label={`Edit task "${task.title}"`}
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 inline mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
              <span className="hidden sm:inline">Edit</span>
            </button>
            <button
              onClick={handleDelete}
              className="px-2.5 py-1.5 sm:px-3 sm:py-1.5 bg-gradient-to-r from-red-500 to-red-600 text-white rounded-lg hover:from-red-600 hover:to-red-700 text-xs sm:text-sm font-medium transition-all duration-200 shadow-sm hover:shadow-md"
              aria-label={`Delete task "${task.title}"`}
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 inline mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
              <span className="hidden sm:inline">Delete</span>
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default TaskItem;