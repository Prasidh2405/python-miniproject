# MicroIntern - Micro-Internship Platform

A comprehensive Django-based platform connecting students with micro-internships, featuring an AI-powered skill matching engine using NumPy and Pandas.

## Features

### Core Functionality
- **Smart Skill Matching**: Uses NumPy for cosine similarity and Pandas for ranking to match students with internships
- **Role-Based System**: Separate interfaces for Students, Companies, and Admins
- **Task Management**: Companies assign tasks, students submit work
- **Evaluation System**: Companies score submissions with feedback
- **Certificate Generation**: Automatic PDF certificates using ReportLab upon internship completion

### For Students
- Create profile with skills
- Browse internships with match scores (0-100%)
- Apply to matched opportunities
- Submit task files
- Track submission status
- Receive feedback and ratings
- Download completion certificates

### For Companies
- Create company profile
- Post micro-internship opportunities
- View matched students automatically
- Manage applicants (accept/reject)
- Create and assign tasks
- Evaluate submissions
- Issue certificates

## Technology Stack

- **Backend**: Django 4.2.9
- **Database**: SQLite3
- **Matching Engine**: NumPy + Pandas
- **PDF Generation**: ReportLab
- **Frontend**: HTML, CSS (Modern Glassmorphism Design), Vanilla JavaScript
- **Image Processing**: Pillow

## Project Structure

```
microintern/
├── microintern/           # Main project settings
├── accounts/              # User authentication & profiles
├── internships/           # Internship posting & management
├── tasks/                 # Task creation & assignment
├── submissions/           # File uploads & evaluations
├── matching/              # NumPy/Pandas matching engine
├── certificates/          # PDF certificate generation
├── templates/             # HTML templates
├── static/                # CSS, JavaScript, images
│   ├── css/
│   └── js/
├── media/                 # User uploads (auto-created)
├── db.sqlite3            # Database
├── manage.py
└── requirements.txt
```

## Installation & Setup

### Prerequisites
- Python 3.8+ installed
- pip package manager

### Steps

1. **Install Dependencies**
```bash
cd microintern
pip install -r requirements.txt
```

2. **Apply Migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

3. **Create Superuser (Admin)**
```bash
python manage.py createsuperuser
```

4. **Run Development Server**
```bash
python manage.py runserver
```

5. **Access the Platform**
- Main site: http://localhost:8000/
- Admin panel: http://localhost:8000/admin/

## How the Skill Matching Works

The matching engine (`matching/engine.py`) uses vector-based similarity:

1. **Skill Vectorization**: Convert student skills and internship requirements into binary vectors
2. **Cosine Similarity**: Calculate similarity using NumPy
   ```
   similarity = (A·B) / (||A|| ||B||)
   ```
3. **Ranking**: Use Pandas DataFrame to sort and rank internships by match score
4. **Display**: Show top matches to students with percentage scores

Example:
- Student Skills: `['Python', 'Django', 'SQL']`
- Internship Needs: `['Python', 'Django', 'REST API']`
- Match Score: **66.67%** (2 out of 3 skills match)

## Usage Workflow

### Student Journey
1. Register → Create Profile → Add Skills
2. Browse Internships (sorted by match score)
3. Apply to top matches
4. Get AcceptedSubmit Tasks
5. Receive Evaluation
6. Download Certificate

### Company Journey
1. Register → Create Company Profile
2. Post Internship with required skills
3. View matched applicants
4. Accept students
5. Assign tasks
6. Evaluate submissions
7. Auto-issue certificates

## Database Models

- **User**: Custom user model with role field (student/company/admin)
- **StudentProfile**: Skills (JSON), education, resume, rating
- **CompanyProfile**: Company info, domain, verification status
- **Internship**: Title, description, required skills (JSON), stipend
- **Application**: Student applications with match scores
- **Task**: Assigned tasks with deadlines
- **Submission**: File uploads with scores and feedback
- **Certificate**: Auto-generated with unique IDs

## API Endpoints (URL Patterns)

### Authentication
- `/accounts/register/` - User registration
- `/accounts/login/` - Login
- `/accounts/logout/` - Logout

### Profiles
- `/accounts/profile/student/create/` - Create student profile
- `/accounts/profile/company/create/` - Create company profile
- `/accounts/dashboard/` - Role-based dashboard

### Internships
- `/internships/` - List all internships
- `/internships/<id>/` - Internship details
- `/internships/create/` - Post new internship (company only)
- `/internships/<id>/apply/` - Apply to internship
- `/internships/<id>/applicants/` - View applicants (company only)

### Tasks & Submissions
- `/tasks/` - List tasks
- `/tasks/internship/<id>/create/` - Create task
- `/submissions/task/<id>/submit/` - Submit task
- `/submissions/<id>/evaluate/` - Evaluate submission (company only)

### Certificates
- `/certificates/` - List certificates
- `/certificates/<id>/download/` - Download PDF

## Admin Panel

Access at `/admin/` to manage:
- Users and profiles
- Internships and applications
- Tasks and submissions
- Certificates

## Features to Explore

1. **Match Score Calculation**: Check `matching/engine.py` for the algorithm
2. **Certificate PDF**: See `certificates/generator.py` for ReportLab usage
3. **Modern UI**: Check `static/css/style.css` for glassmorphism effects
4. **Role-Based Access**: Views have decorators and permission checks

## Development Notes

- Database uses JSONField for flexible skill storage
- Match scores calculated on-the-fly using NumPy
- Pandas used for efficient filtering and ranking
- PDFs generated with custom ReportLab templates
- Responsive design works on mobile and desktop

## Future Enhancements

- Email notifications
- Advanced search and filters
- Skill recommendation system
- Analytics dashboard
- Mobile app integration
- Video submissions
- Live chat system

## Credits

Built as a comprehensive micro-internship management platform with intelligent skill matching.

## License

Educational project - Free to use and modify.
