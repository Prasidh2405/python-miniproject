# Quick Start Guide - MicroIntern Platform

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

```bash
cd microintern
pip install -r requirements.txt
```

**What gets installed:**
- Django 4.2.9
- NumPy (for skill matching)
- Pandas (for data ranking)
- ReportLab (for certificates)
- Pillow (for image handling)

### Step 2: Set Up Database

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates all the tables in SQLite3.

### Step 3: Create Admin User

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 4: Run the Server

```bash
python manage.py runserver
```

Visit: **http://localhost:8000/**

## 🎯 Try It Out

### Test as Student

1. Click **"Sign Up"**
2. Choose **"Student"** role
3. Create profile with skills:
   - ✅ Python
   - ✅ Django
   - ✅ SQL

4. Browse internships → See match scores!

### Test as Company

1. Register new account as **"Company"**
2. Create company profile
3. Click **"Post Internship"**
4. Add required skills:
   - Python
   - Django
   - REST API

5. View applicants with match scores

### See the Magic

Student's match score: **66.67%** (2 out of 3 skills match)

## 📂 Key Files to Explore

| File | What It Does |
|------|-------------|
| `matching/engine.py` | NumPy + Pandas skill matching algorithm |
| `certificates/generator.py` | ReportLab PDF generation |
| `static/css/style.css` | Modern UI with glassmorphism |
| `accounts/views.py` | Authentication and dashboards |
| `internships/views.py` | Internship CRUD and applications |

## 🎨 Features You'll See

- **Gradient Backgrounds**: Beautiful purple-to-pink gradients
- **Match Scores**: Color-coded percentages on internship cards
- **Glassmorphism Cards**: Semi-transparent with blur effects
- **Smooth Animations**: Hover effects and transitions
- **Auto Messages**: Success/error notifications

## 📱 Screenshots Coming To Life

1. **Landing Page**: Full-screen hero with gradient
2. **Student Dashboard**: Stats cards + top matches
3. **Internship Listing**: Cards with match score badges
4. **Certificate**: Professional PDF download

## ⚡ Quick Commands

```bash
# Create new superuser
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# Accessadmin panel
# Visit: http://localhost:8000/admin/

# Check installed apps
python manage.py showmigrations

# Collect static files (for production)
python manage.py collectstatic
```

## 🧪 Testing the Complete Flow

### End-to-End Test (10 minutes)

1. **Student Registration** (2 min)
   - Register → Add 3 skills → Upload resume

2. **Company Setup** (2 min)
   - Register → Company profile → Post internship

3. **Application** (2 min)
   - Student applies → See match score → Add cover letter

4. **Acceptance** (1 min)
   - Company views applicants → Accept student

5. **Task Assignment** (2 min)
   - Company creates task → Student sees in dashboard

6. **Submission** (1 min)
   - Student uploads file

7. **Evaluation** (1 min)
   - Company scores submission

8. **Certificate** (1 min)
   - Auto-generated → Student downloads PDF

## 🎓 What Makes This Special

### 1. Smart Matching (NumPy)
```python
# Automatic similarity calculation
cosine_similarity([1,1,0,1], [1,1,1,0]) = 66.67%
```

### 2. Intelligent Ranking (Pandas)
```python
# Sorted by best matches first
df.sort_values(by=['match_score'], ascending=False)
```

### 3. Professional Certificates (ReportLab)
- Custom layouts
- Unique certificate IDs
- Auto-fill all details
- Download as PDF

### 4. Modern Design
- CSS Gradients
- Glassmorphism
- Responsive Grid
- Smooth Animations

## 🌟 Pro Tips

1. **Use Admin Panel**: Manage all data at `/admin/`
2. **Check Match Scores**: Higher = better fit
3. **Complete All Tasks**: Auto-generates certificate
4. **Download Certificates**: Keep as proof of completion
5. **Edit Profiles**: Update skills anytime

## 🎉 You're All Set!

Your platform is ready to:
- ✅ Match students with internships
- ✅ Manage applications
- ✅ Track submissions
- ✅ Issue certificates
- ✅ Look amazing doing it!

**Enjoy your micro-internship platform! 🚀**
