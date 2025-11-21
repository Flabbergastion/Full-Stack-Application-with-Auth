# Contributing to Task Manager

Thank you for your interest in contributing to this project! This document provides guidelines and best practices for development.

## Development Setup

1. Clone the repository
2. Run the setup script: `./setup.sh`
3. Start the development servers: `./start-dev.sh`

## Code Style

### Backend (Python)
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Use type hints where appropriate

### Frontend (React)
- Use functional components with hooks
- Keep components small and focused
- Use meaningful component and variable names
- Follow consistent naming conventions (PascalCase for components, camelCase for functions/variables)
- Add comments for complex logic

## Best Practices

### Security
- Never commit `.env` files
- Always validate user input on both frontend and backend
- Use parameterized queries (SQLAlchemy handles this)
- Keep dependencies up to date

### Database
- Always create migrations for schema changes
- Test migrations both up and down
- Never delete migrations that have been committed

### API Development
- Follow RESTful conventions
- Return appropriate HTTP status codes
- Include error messages in responses
- Document new endpoints in README.md

### Frontend Development
- Handle loading and error states
- Provide user feedback for actions
- Ensure responsive design
- Test on different screen sizes

## Testing

Before submitting changes:
1. Test all authentication flows
2. Test CRUD operations for all resources
3. Check for console errors
4. Verify responsive design
5. Test with different user accounts

## Git Workflow

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Commit with descriptive messages: `git commit -m "Add: description of changes"`
4. Push to your branch: `git push origin feature/your-feature-name`
5. Create a pull request

## Commit Message Guidelines

- Use present tense ("Add feature" not "Added feature")
- Start with a verb (Add, Update, Fix, Remove, etc.)
- Keep the first line under 50 characters
- Add detailed description if needed

Examples:
- `Add: User profile page`
- `Fix: Task deletion authorization bug`
- `Update: Improve dashboard loading performance`

## Adding New Features

### Backend
1. Update models if needed
2. Create migration: `flask db migrate -m "Description"`
3. Apply migration: `flask db upgrade`
4. Add routes in `app.py`
5. Test with demo user
6. Update API documentation in README

### Frontend
1. Create new component in `src/components/`
2. Add route in `App.js` if needed
3. Style in corresponding CSS file
4. Test functionality
5. Check responsive design

## Need Help?

- Check existing code for examples
- Review the README.md for setup instructions
- Look at the models.py for database schema
- Examine app.py for API route patterns

## Thank You!

Your contributions make this project better for everyone. Happy coding! 🚀
