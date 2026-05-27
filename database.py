import sqlite3

DB_NAME = 'skillhunt.db'

# Database Connection
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# Database + Tables Banao
def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Categories Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            icon TEXT,
            slug TEXT
        )
    ''')

    # Courses Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER,
            name TEXT NOT NULL,
            institute TEXT,
            fees TEXT,
            duration TEXT,
            mode TEXT,
            city TEXT,
            location TEXT,
            faculty_count INTEGER DEFAULT 1,
            description TEXT,
            syllabus TEXT,
            inclusions TEXT,
            exclusions TEXT,
            rating REAL DEFAULT 0,
            total_reviews INTEGER DEFAULT 0,
            is_featured INTEGER DEFAULT 0
        )
    ''')

    # Inquiries Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER,
            full_name TEXT,
            phone TEXT,
            email TEXT,
            preferred_batch TEXT,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Sample Data — sirf ek baar insert hoga
    cursor.execute("SELECT COUNT(*) FROM categories")
    if cursor.fetchone()[0] == 0:
        # Categories
        categories = [
            ('JEE / NEET', '🎯', 'jee-neet'),
            ('UPSC / Gov Exams', '🏛️', 'upsc'),
            ('Language Classes', '🌐', 'language'),
            ('School Tuition', '📚', 'school-tuition'),
            ('Coding / IT', '💻', 'coding'),
            ('Corporate Training', '👔', 'corporate'),
        ]
        cursor.executemany(
            "INSERT INTO categories (name, icon, slug) VALUES (?,?,?)",
            categories
        )

        # Sample Courses
        courses = [
            (1, 'JEE Mains Complete Batch 2026', 'Aakash Institute',
             '₹45,000', '12 Months', 'Hybrid', 'Pune', 'FC Road, Pune', 5,
             'Complete JEE preparation with expert faculty.',
             'Month 1: Physics\nMonth 2: Chemistry\nMonth 3: Maths',
             'Study Material,Mock Tests,Doubt Sessions',
             'Hostel,Food', 4.5, 120, 1),

            (1, 'NEET Foundation Course', 'Resonance Coaching',
             '₹38,000', '10 Months', 'Offline', 'Pune', 'Kothrud, Pune', 4,
             'Comprehensive NEET preparation with expert teachers.',
             'Month 1: Biology\nMonth 2: Physics\nMonth 3: Chemistry',
             'Study Material,Weekly Tests',
             'Hostel,Food', 4.3, 85, 1),

            (2, 'UPSC CSE Complete Course', 'Chanakya IAS Academy',
             '₹55,000', '18 Months', 'Offline', 'Pune', 'Shivajinagar, Pune', 6,
             'Full UPSC preparation GS + CSAT + Interview guidance.',
             'Month 1-3: History\nMonth 4-6: Polity\nMonth 7-9: Economy',
             'Notes,Test Series,Interview Practice',
             'Accommodation,Meals', 4.7, 200, 1),

            (5, 'Full Stack Web Development', 'TechLearn Institute',
             '₹25,000', '6 Months', 'Hybrid', 'Pune', 'Hinjewadi, Pune', 3,
             'HTML to React and Node.js with live projects.',
             'Month 1: HTML CSS JS\nMonth 2: React\nMonth 3: Node.js',
             'Projects,Certificate,Placement Support',
             'Laptop,Internet', 4.6, 150, 1),

            (3, 'Spoken English Course', 'British Language Center',
             '₹8,000', '3 Months', 'Online', 'Pune', 'Online', 2,
             'Improve English speaking and grammar skills.',
             'Week 1-4: Grammar\nWeek 5-8: Speaking\nWeek 9-12: Advanced',
             'Live Sessions,Recorded Videos',
             'Nothing Extra', 4.2, 60, 0),

            (4, 'Class 10 Science & Maths', 'Bright Future Tutorials',
             '₹6,000', '1 Year', 'Offline', 'Pune', 'Wakad, Pune', 2,
             'Expert tuition for Class 10 Maharashtra Board students.',
             'Term 1: Algebra\nTerm 2: Science\nTerm 3: Revision',
             'Notes,Practice Papers',
             'Books', 4.4, 40, 0),
        ]
        cursor.executemany('''
            INSERT INTO courses 
            (category_id, name, institute, fees, duration, mode, city, 
             location, faculty_count, description, syllabus, inclusions, 
             exclusions, rating, total_reviews, is_featured)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        ''', courses)

    conn.commit()
    conn.close()
    print("✅ Database ready!")

# --- Query Functions ---

def get_featured_courses():
    conn = get_connection()
    courses = conn.execute('''
        SELECT c.*, cat.name as cat_name, cat.icon as cat_icon
        FROM courses c
        LEFT JOIN categories cat ON c.category_id = cat.id
        WHERE c.is_featured = 1
        ORDER BY c.rating DESC
    ''').fetchall()
    conn.close()
    return courses

def get_categories():
    conn = get_connection()
    cats = conn.execute("SELECT * FROM categories").fetchall()
    conn.close()
    return cats

def get_cities():
    conn = get_connection()
    cities = conn.execute(
        "SELECT DISTINCT city FROM courses ORDER BY city"
    ).fetchall()
    conn.close()
    return cities

def get_courses(search='', category='', mode='', city=''):
    conn = get_connection()
    query = '''
        SELECT c.*, cat.name as cat_name, cat.icon as cat_icon
        FROM courses c
        LEFT JOIN categories cat ON c.category_id = cat.id
        WHERE 1=1
    '''
    params = []

    if search:
        query += " AND (c.name LIKE ? OR c.institute LIKE ?)"
        params += [f'%{search}%', f'%{search}%']
    if category:
        query += " AND c.category_id = ?"
        params.append(category)
    if mode:
        query += " AND c.mode = ?"
        params.append(mode)
    if city:
        query += " AND c.city LIKE ?"
        params.append(f'%{city}%')

    query += " ORDER BY c.rating DESC"
    courses = conn.execute(query, params).fetchall()
    conn.close()
    return courses

def get_course_by_id(id):
    conn = get_connection()
    course = conn.execute('''
        SELECT c.*, cat.name as cat_name, cat.icon as cat_icon
        FROM courses c
        LEFT JOIN categories cat ON c.category_id = cat.id
        WHERE c.id = ?
    ''', (id,)).fetchone()
    conn.close()
    return course

def save_inquiry(course_id, name, phone, email, batch, message):
    conn = get_connection()
    conn.execute('''
        INSERT INTO inquiries 
        (course_id, full_name, phone, email, preferred_batch, message)
        VALUES (?,?,?,?,?,?)
    ''', (course_id, name, phone, email, batch, message))
    conn.commit()
    conn.close()