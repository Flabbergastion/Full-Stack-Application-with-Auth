import React, { useState, useEffect } from 'react';
import CategoryForm from './CategoryForm';
import './Categories.css';

function Categories({ user }) {
  const [categories, setCategories] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [editingCategory, setEditingCategory] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCategories();
  }, []);

  const fetchCategories = async () => {
    try {
      const response = await fetch('/api/categories', {
        credentials: 'include',
      });
      if (response.ok) {
        const data = await response.json();
        setCategories(data);
      }
    } catch (error) {
      console.error('Failed to fetch categories:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteCategory = async (categoryId) => {
    if (!window.confirm('Are you sure? Tasks in this category will become uncategorized.')) {
      return;
    }

    try {
      const response = await fetch(`/api/categories/${categoryId}`, {
        method: 'DELETE',
        credentials: 'include',
      });

      if (response.ok) {
        setCategories(categories.filter(c => c.id !== categoryId));
      }
    } catch (error) {
      console.error('Failed to delete category:', error);
    }
  };

  const handleCategorySaved = (savedCategory) => {
    if (editingCategory) {
      setCategories(categories.map(c => c.id === savedCategory.id ? savedCategory : c));
    } else {
      setCategories([...categories, savedCategory]);
    }
    setShowForm(false);
    setEditingCategory(null);
  };

  const handleEditCategory = (category) => {
    setEditingCategory(category);
    setShowForm(true);
  };

  const handleCancelForm = () => {
    setShowForm(false);
    setEditingCategory(null);
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div className="categories-container">
      <div className="categories-header">
        <h1>My Categories</h1>
        <button
          className="btn btn-primary"
          onClick={() => setShowForm(true)}
        >
          + New Category
        </button>
      </div>

      {showForm && (
        <CategoryForm
          category={editingCategory}
          onSave={handleCategorySaved}
          onCancel={handleCancelForm}
        />
      )}

      {categories.length === 0 ? (
        <div className="card empty-message">
          <p>No categories yet. Create your first category to organize your tasks!</p>
        </div>
      ) : (
        <div className="categories-grid">
          {categories.map(category => (
            <div key={category.id} className="category-card card">
              <div className="category-header">
                <div
                  className="category-color"
                  style={{ backgroundColor: category.color }}
                />
                <h3>{category.name}</h3>
              </div>

              <div className="category-info">
                <span className="category-task-count">
                  {category.tasks?.length || 0} tasks
                </span>
              </div>

              <div className="category-actions">
                <button
                  className="btn btn-secondary btn-small"
                  onClick={() => handleEditCategory(category)}
                >
                  Edit
                </button>
                <button
                  className="btn btn-danger btn-small"
                  onClick={() => handleDeleteCategory(category.id)}
                >
                  Delete
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default Categories;
