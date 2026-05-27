from flask import Flask, render_template, request, redirect, url_for
import database

app = Flask(__name__)

# Home Page
@app.route('/')
def index():
    courses = database.get_featured_courses()
    categories = database.get_categories()
    return render_template('index.html', courses=courses, categories=categories)

# All Courses Page
@app.route('/courses')
def courses():
    search   = request.args.get('search', '')
    category = request.args.get('category', '')
    mode     = request.args.get('mode', '')
    city     = request.args.get('city', '')
    
    courses    = database.get_courses(search, category, mode, city)
    categories = database.get_categories()
    cities     = database.get_cities()
    
    return render_template('courses.html', 
                           courses=courses, 
                           categories=categories,
                           cities=cities,
                           search=search,
                           selected_category=category,
                           selected_mode=mode,
                           selected_city=city)

# Course Detail Page
@app.route('/course/<int:id>')
def course_detail(id):
    course = database.get_course_by_id(id)
    if not course:
        return redirect(url_for('courses'))
    return render_template('course_detail.html', course=course)

# Inquiry Form Submit
@app.route('/inquiry', methods=['POST'])
def inquiry():
    name    = request.form.get('full_name')
    phone   = request.form.get('phone')
    email   = request.form.get('email')
    batch   = request.form.get('preferred_batch')
    message = request.form.get('message')
    course_id = request.form.get('course_id')
    
    database.save_inquiry(course_id, name, phone, email, batch, message)
    return redirect(url_for('course_detail', id=course_id) + '?success=1')

# App Start
if __name__ == '__main__':
    database.init_db()
    app.run(debug=True)