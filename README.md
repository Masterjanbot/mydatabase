# Grocery Store Management System

A comprehensive, production-ready Django application for managing grocery store operations with modern UI, AI integration, and multilingual support.

## 🚀 Features

### 📦 Product Management
- Full CRUD operations for products
- Category management system
- Stock tracking with low-stock alerts
- Barcode support
- Product image uploads
- Bulk operations support

### 📊 Professional Dashboard
- Real-time sales analytics
- Interactive charts using Chart.js
- Daily/monthly sales reports
- Best-selling products insights
- System metrics and KPIs
- Responsive card-based layout

### 🤖 AI Chat Integration
- Built-in AI assistant for store queries
- Real-time chat interface
- Conversation history
- Suggested questions
- Modern chat UI with typing indicators

### 🌐 Multilingual Support
- English and Dari (Persian) languages
- Django i18n integration
- Language switcher in navigation
- RTL support for Dari

### 🎨 Modern UI/UX
- Tailwind CSS for styling
- Dark/Light mode toggle
- Fully responsive design
- Beautiful animations and transitions
- Professional color scheme
- Component-based architecture

### 🔐 Authentication & Security
- Custom user model with roles
- Role-based access control (Admin/Manager/Staff/Cashier)
- Secure authentication system
- User profiles management

### 📅 Reporting & Analytics
- Daily sales reports
- Monthly summaries
- Stock movement tracking
- User activity logs
- Exportable reports

## 🛠️ Technology Stack

- **Backend**: Django 6.0
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Frontend**: Tailwind CSS, JavaScript
- **Charts**: Chart.js
- **Icons**: Font Awesome
- **Authentication**: Django's built-in auth system (customized)
- **Internationalization**: Django i18n

## 📁 Project Structure

```
grocery_store/
├── grocery_store/          # Main project settings
├── products/               # Product management app
├── dashboard/              # Dashboard and analytics app
├── users/                  # User management app
├── ai_chat/                # AI chat integration app
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS, images)
├── media/                  # User uploaded files
├── locale/                 # Translation files
└── requirements.txt        # Python dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd grocery-store-management
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python create_superuser.py
   ```
   - Username: `admin`
   - Password: `admin123`

6. **Create sample data**
   ```bash
   python create_sample_data.py
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open http://127.0.0.1:8000 in your browser
   - Login with admin credentials

## 📱 Screenshots

### Dashboard
- Modern card-based layout
- Real-time statistics
- Interactive charts
- Quick access to all features

### Product Management
- Grid view with product cards
- Advanced filtering and search
- Image previews
- Stock status indicators

### AI Chat
- Modern chat interface
- Real-time messaging
- Suggested questions
- Conversation history

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
```

### Production Settings
For production deployment:

1. Set `DEBUG=False`
2. Configure proper database (PostgreSQL recommended)
3. Set up static files serving
4. Configure email settings
5. Set up security headers

## 🌍 Internationalization

### Adding New Languages

1. **Create language directory**
   ```bash
   mkdir locale/<language_code>/LC_MESSAGES
   ```

2. **Generate translation files**
   ```bash
   python manage.py makemessages -l <language_code>
   ```

3. **Edit translations**
   - Open `locale/<language_code>/LC_MESSAGES/django.po`
   - Add translations for all strings

4. **Compile translations**
   ```bash
   python manage.py compilemessages
   ```

### Supported Languages
- English (`en`)
- Dari/Persian (`fa`)

## 🤖 AI Integration

The AI chat system is designed to integrate with various AI services:

### Current Implementation
- Mock AI responses for demonstration
- Basic conversation management
- Session tracking

### Production Integration
To integrate with real AI services:

1. **OpenAI Integration**
   ```python
   # In ai_chat/views.py
   import openai
   
   def generate_ai_response(self, message):
       response = openai.ChatCompletion.create(
           model="gpt-3.5-turbo",
           messages=[{"role": "user", "content": message}]
       )
       return response.choices[0].message.content
   ```

2. **Environment Variables**
   ```env
   OPENAI_API_KEY=your-openai-key
   ```

## 📊 Database Schema

### Core Models
- **User**: Custom user model with roles
- **Category**: Product categories
- **Product**: Products with pricing and stock
- **Sale**: Sales transactions
- **StockMovement**: Inventory tracking
- **ChatSession**: AI chat sessions
- **ChatMessage**: Chat messages
- **DailySalesReport**: Daily analytics
- **Notification**: System notifications

## 🔒 Security Features

- CSRF protection
- SQL injection prevention
- XSS protection
- Secure password hashing
- Role-based access control
- Input validation
- File upload security

## 📈 Performance Optimization

- Database indexing
- Query optimization
- Static file compression
- Image optimization
- Caching strategies
- Lazy loading

## 🚀 Deployment

### Docker Deployment
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

### Production Deployment
1. **Web Server**: Nginx or Apache
2. **Application Server**: Gunicorn or uWSGI
3. **Database**: PostgreSQL
4. **Static Files**: AWS S3 or similar
5. **Monitoring**: Sentry or similar

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

## 📝 API Documentation

The system provides REST API endpoints for:

- Product management
- Sales data
- User management
- Analytics data
- Chat functionality

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

- Create an issue on GitHub
- Email: support@grocery-store-system.com
- Documentation: [Link to docs]

## 🗺️ Roadmap

### Upcoming Features
- [ ] Advanced reporting with PDF export
- [ ] Mobile app (React Native)
- [ ] Inventory forecasting
- [ ] Customer management system
- [ ] Supplier management
- [ ] Barcode scanning integration
- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] Advanced AI features
- [ ] Multi-store support

### Version History
- **v1.0.0** - Initial release with core features
- **v1.1.0** - AI chat integration
- **v1.2.0** - Multilingual support
- **v2.0.0** - Advanced analytics and reporting

## 🎯 Best Practices

This project follows Django best practices:

- Clean, modular code structure
- Proper separation of concerns
- Comprehensive error handling
- Security-first approach
- Performance optimization
- Comprehensive testing
- Clear documentation

## 🌟 Acknowledgments

- Django Framework
- Tailwind CSS
- Chart.js
- Font Awesome
- All contributors and testers

---

**Grocery Store Management System** - Modern, scalable, and feature-rich solution for grocery store operations.
#   m y d a t a b a s e  
 