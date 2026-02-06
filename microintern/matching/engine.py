"""
Skill Matching Engine using NumPy and Pandas
Calculates similarity between student skills and internship requirements
"""
import numpy as np
import pandas as pd
from typing import List, Tuple


def create_skill_universe(student_skills: List[str], internship_skills: List[str]) -> List[str]:
    """Create a universe of all unique skills"""
    all_skills = set(student_skills + internship_skills)
    return sorted(list(all_skills))


def vectorize_skills(skills: List[str], skill_universe: List[str]) -> np.ndarray:
    """
    Convert skill list to binary vector based on skill universe
    
    Example:
        skill_universe = ['Python', 'Java', 'SQL', 'Django']
        skills = ['Python', 'Django']
        result = [1, 0, 0, 1]
    """
    vector = np.zeros(len(skill_universe))
    for i, skill in enumerate(skill_universe):
        if skill in skills:
            vector[i] = 1
    return vector


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two vectors
    
    Formula: cos(θ) = (A · B) / (||A|| ||B||)
    
    Returns value between 0 and 1, where:
    - 1 = perfect match
    - 0 = no match
    """
    dot_product = np.dot(vec1, vec2)
    magnitude1 = np.linalg.norm(vec1)
    magnitude2 = np.linalg.norm(vec2)
    
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    
    similarity = dot_product / (magnitude1 * magnitude2)
    return similarity


def calculate_match_score(student_profile, internship) -> float:
    """
    Calculate match percentage between student and internship
    
    Args:
        student_profile: StudentProfile instance
        internship: Internship instance
    
    Returns:
        Match percentage (0-100)
    """
    student_skills = student_profile.skills if student_profile.skills else []
    internship_skills = internship.required_skills if internship.required_skills else []
    
    if not student_skills or not internship_skills:
        return 0.0
    
    # Create skill universe
    skill_universe = create_skill_universe(student_skills, internship_skills)
    
    # Vectorize skills
    student_vector = vectorize_skills(student_skills, skill_universe)
    internship_vector = vectorize_skills(internship_skills, skill_universe)
    
    # Calculate cosine similarity
    similarity = cosine_similarity(student_vector, internship_vector)
    
    # Convert to percentage
    match_percentage = round(similarity * 100, 2)
    
    return match_percentage


def rank_internships_for_student(student_profile):
    """
    Rank all active internships for a student using Pandas
    
    Args:
        student_profile: StudentProfile instance
    
    Returns:
        List of internships with match_score attribute, sorted by score
    """
    from internships.models import Internship
    
    # Get all active internships
    internships = Internship.objects.filter(is_active=True).select_related('company')
    
    if not internships.exists():
        return []
    
    # Create DataFrame for batch processing
    data = []
    for internship in internships:
        match_score = calculate_match_score(student_profile, internship)
        data.append({
            'internship': internship,
            'match_score': match_score,
            'company_name': internship.company.company_name,
            'title': internship.title,
            'posted_date': internship.posted_date,
        })
    
    # Convert to DataFrame
    df = pd.DataFrame(data)
    
    # Sort by match score (descending) and posted date (descending)
    df = df.sort_values(by=['match_score', 'posted_date'], ascending=[False, False])
    
    # Add match_score as attribute to internship objects
    ranked_internships = []
    for _, row in df.iterrows():
        internship = row['internship']
        internship.match_score = row['match_score']
        ranked_internships.append(internship)
    
    return ranked_internships


def get_top_students_for_internship(internship, limit=10):
    """
    Get top matching students for an internship using Pandas
    
    Args:
        internship: Internship instance
        limit: Maximum number of students to return
    
    Returns:
        DataFrame with top students and their match scores
    """
    from accounts.models import StudentProfile
    
    students = StudentProfile.objects.all()
    
    if not students.exists():
        return pd.DataFrame()
    
    # Calculate match scores for all students
    data = []
    for student in students:
        match_score = calculate_match_score(student, internship)
        data.append({
            'student_id': student.id,
            'full_name': student.full_name,
            'match_score': match_score,
            'rating': float(student.rating),
            'skills': student.get_skills_display(),
        })
    
    # Convert to DataFrame
    df = pd.DataFrame(data)
    
    # Sort by match score and rating
    df = df.sort_values(by=['match_score', 'rating'], ascending=[False, False])
    
    # Return top students
    return df.head(limit)


def analyze_skill_demand():
    """
    Analyze skill demand across all internships using Pandas
    
    Returns:
        DataFrame with skill demand statistics
    """
    from internships.models import Internship
    
    internships = Internship.objects.filter(is_active=True)
    
    # Collect all required skills
    all_skills = []
    for internship in internships:
        if internship.required_skills:
            all_skills.extend(internship.required_skills)
    
    if not all_skills:
        return pd.DataFrame()
    
    # Count skill occurrences
    skill_counts = pd.Series(all_skills).value_counts()
    
    # Create DataFrame
    df = pd.DataFrame({
        'skill': skill_counts.index,
        'demand_count': skill_counts.values,
        'percentage': (skill_counts.values / len(internships) * 100).round(2)
    })
    
    return df
