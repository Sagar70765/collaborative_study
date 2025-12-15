# Collaborative Study Notes

A full-stack web application for creating, sharing, and managing study notes collaboratively. Built with Django REST Framework, React, and TypeScript.

## 🌟 Features

### Core Functionality
- **User Authentication**: Secure JWT-based authentication system
- **Study Notes CRUD**: Create, read, update, and delete study notes
- **Collaborative Sharing**: Share notes publicly or keep them private
- **Tag System**: Organize notes with customizable tags
- **User Permissions**: Users can only edit/delete their own notes
- **Responsive Design**: Works seamlessly on desktop and mobile devices

### Technical Features
- **Django REST Framework**: RESTful API with proper authentication
- **React + TypeScript**: Modern frontend with type safety
- **Protected Routes**: Authentication-based route protection
- **Real-time Updates**: Instant UI updates after CRUD operations
- **Modern UI**: Gradient backgrounds, glassmorphism effects, and smooth animations

## 🛠️ Technology Stack

### Backend
- **Django 6.0**: Web framework
- **Django REST Framework**: API development
- **Django Simple JWT**: JWT authentication
- **SQLite**: Database (can be switched to MySQL/PostgreSQL)
- **CORS Headers**: Cross-origin resource sharing

### Frontend
- **React 18**: UI library
- **TypeScript**: Type safety
- **React Router DOM**: Client-side routing
- **Axios**: HTTP client
- **CSS3**: Styling with modern effects

## 📁 Project Structure

```
collaborative-study/
├── backend/                 # Django project settings
├── api/                    # Django app (models, views, serializers)
├── frontend/               # React TypeScript application
│   ├── src/
│   │   ├── components/    # Reusable components
│   │   ├── contexts/      # React contexts (Auth)
│   │   ├── pages/         # Page components
│   │   └── App.tsx        # Main app component
│   └── public/            # Static files
├── manage.py              # Django management script
└── README.md              # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- pip (Python package manager)
- npm or yarn (Node package manager)

### Backend Setup

1. **Install Python dependencies**:
   ```bash
   pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
   ```

2. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create a superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

4. **Start the Django server**:
   ```bash
   python manage.py runserver 0.0.0.0:8001
   ```

The API will be available at `http://localhost:8001/api/`

### Frontend Setup

1. **Navigate to the frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the React development server**:
   ```bash
   npm start
   ```

The React app will be available at `http://localhost:3000`

## 🔗 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/refresh/` - Refresh JWT token

### Study Notes
- `GET /api/notes/` - List all notes (public + user's own)
- `POST /api/notes/` - Create new note
- `GET /api/notes/{id}/` - Retrieve specific note
- `PUT /api/notes/{id}/` - Update note (owner only)
- `DELETE /api/notes/{id}/` - Delete note (owner only)
- `GET /api/notes/my/` - List user's own notes

### Tags
- `GET /api/tags/` - List all tags
- `POST /api/tags/` - Create new tag
- `GET /api/tags/{id}/` - Retrieve specific tag
- `PUT /api/tags/{id}/` - Update tag
- `DELETE /api/tags/{id}/` - Delete tag

## 🎯 Usage Guide

### Registration & Login
1. Visit the homepage at `http://localhost:3000`
2. Click "Register" to create a new account
3. Or click "Login" if you already have an account
4. After authentication, you'll be redirected to the dashboard

### Creating Notes
1. Click "Create New Note" from the dashboard or navigation
2. Fill in the title, content, and optional category
3. Select relevant tags or create new ones
4. Choose whether to make the note public or private
5. Click "Create Note" to save

### Managing Notes
- **View Notes**: Browse all notes from the "Notes" page
- **Edit Notes**: Click on a note and use the "Edit" button (only for your own notes)
- **Delete Notes**: Use the "Delete" button on the note detail page (only for your own notes)
- **Filter Notes**: Use filter buttons to view "All", "My", or "Public" notes

### Tags
- Tags help organize notes by subject or topic
- Each tag has a unique color for visual identification
- Tags can be added or removed when creating/editing notes

## 🔒 Security Features

### Authentication
- JWT tokens for secure API access
- Tokens expire after 60 minutes (configurable)
- Refresh tokens for extended sessions

### Authorization
- Users can only access their own notes for editing/deleting
- Public notes are readable by all authenticated users
- Private notes are only visible to the owner

### Data Validation
- Input validation on both frontend and backend
- SQL injection protection through Django ORM
- XSS protection through proper data sanitization

## 🎨 Design Features

### Visual Design
- **Gradient Backgrounds**: Beautiful purple-blue gradients
- **Glassmorphism**: Translucent cards with backdrop blur
- **Smooth Animations**: Hover effects and transitions
- **Responsive Layout**: Mobile-first design approach
- **Modern Typography**: Inter font family for clean text

### User Experience
- **Intuitive Navigation**: Clear menu structure
- **Loading States**: Feedback during API calls
- **Error Handling**: User-friendly error messages
- **Success Notifications**: Confirmation of actions
- **Protected Routes**: Automatic redirects for unauthorized access

## 🚀 Deployment

### Production Considerations
1. **Database**: Switch from SQLite to PostgreSQL or MySQL
2. **Static Files**: Configure Django to serve static files
3. **CORS**: Update CORS settings for production domain
4. **Environment Variables**: Use environment variables for secrets
5. **Security**: Enable HTTPS and security headers

### Frontend Build
```bash
cd frontend
npm run build
```

The optimized build will be in `frontend/build/`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Initial work - YourGitHubUsername

## 🙏 Acknowledgments

- Django and React communities for excellent documentation
- Material Design for UI inspiration
- Open source contributors who made this possible

---

Built with ❤️ using Django and React