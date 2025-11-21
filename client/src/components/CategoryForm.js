import React, { useState, useEffect } from 'react';
import './CategoryForm.css';

function CategoryForm({ category, onSave, onCancel }) {
  const [formData, setFormData] = useState({
    name: '',
    color: '#3B82F6',
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const colorOptions = [
    { name: 'Blue', value: '#3B82F6' },
    { name: 'Red', value: '#EF4444' },
    { name: 'Green', value: '#10B981' },
    { name: 'Yellow', value: '#F59E0B' },
    { name: 'Purple', value: '#8B5CF6' },
    { name: 'Pink', value: '#EC4899' },
    { name: 'Indigo', value: '#6366F1' },
    { name: 'Teal', value: '#14B8A6' },
  ];

  useEffect(() => {
    if (category) {
      setFormData({
        name: category.name || '',
        color: category.color || '#3B82F6',
      });
    }
  }, [category]);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
    setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const url = category ? `/api/categories/${category.id}` : '/api/categories';
      const method = category ? 'PATCH' : 'POST';

      const response = await fetch(url, {
        method: method,
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include',
        body: JSON.stringify(formData),
      });

      const data = await response.json();

      if (response.ok) {
        onSave(data);
      } else {
        setError(data.error || 'Failed to save category');
      }
    } catch (err) {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="category-form-overlay">
      <div className="category-form-container card">
        <h2>{category ? 'Edit Category' : 'Create New Category'}</h2>
        
        {error && <div className="error-message">{error}</div>}
        
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="name">Category Name *</label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required
              placeholder="e.g., Work, Personal, Shopping"
              autoFocus
            />
          </div>

          <div className="form-group">
            <label>Choose a Color</label>
            <div className="color-picker">
              {colorOptions.map(color => (
                <div
                  key={color.value}
                  className={`color-option ${formData.color === color.value ? 'selected' : ''}`}
                  style={{ backgroundColor: color.value }}
                  onClick={() => setFormData({ ...formData, color: color.value })}
                  title={color.name}
                />
              ))}
            </div>
          </div>

          <div className="category-preview">
            <label>Preview</label>
            <div className="preview-badge">
              <div
                className="preview-color"
                style={{ backgroundColor: formData.color }}
              />
              <span>{formData.name || 'Category Name'}</span>
            </div>
          </div>

          <div className="form-actions">
            <button type="submit" className="btn btn-primary" disabled={loading}>
              {loading ? 'Saving...' : (category ? 'Update Category' : 'Create Category')}
            </button>
            <button type="button" className="btn btn-secondary" onClick={onCancel}>
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default CategoryForm;
