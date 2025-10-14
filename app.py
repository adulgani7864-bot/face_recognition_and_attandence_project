from flask import Flask, render_template, request, jsonify, send_from_directory
import base64
import os
import json
from datetime import datetime, date

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB

# Base directory of this file to make paths robust regardless of CWD
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Ensure required directories exist
os.makedirs(os.path.join(BASE_DIR, 'static', 'captured_faces'), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, 'static', 'photos'), exist_ok=True)

# People data file (shared with registration.py)
PEOPLE_FILE = os.path.join(BASE_DIR, 'people.json')

def load_people():
    try:
        if os.path.exists(PEOPLE_FILE):
            with open(PEOPLE_FILE, 'r') as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
    except Exception:
        pass
    return {}

def atomic_write_json(path, data):
    tmp_path = f"{path}.tmp"
    with open(tmp_path, 'w') as f:
        json.dump(data, f, indent=2)
    os.replace(tmp_path, path)

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/attendance-system')
def attendance_system():
    return render_template('attendance_system.html')

@app.route('/face-detection')
def face_detection():
    return render_template('face_detection.html')

@app.route('/save-face-image', methods=['POST'])
def save_face_image():
    try:
        data = request.get_json()
        if not data or 'image' not in data:
            return jsonify({'success': False, 'error': 'No image provided'})

        image_field = data['image']
        if not isinstance(image_field, str) or not image_field.startswith('data:image/'):
            return jsonify({'success': False, 'error': 'Invalid image format. Expected base64 data URL'})

        header, image_data = image_field.split(',', 1)
        is_png = header.startswith('data:image/png')
        is_jpeg = header.startswith('data:image/jpeg')

        # size guard (~3/4 of base64 length)
        MAX_BASE64_LEN = 14_000_000  # ~10MB decoded
        if len(image_data) > MAX_BASE64_LEN:
            return jsonify({'success': False, 'error': 'Image too large (max 10MB)'})
        
        # Create filename with timestamp including milliseconds to prevent collisions
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')[:-3]  # Remove last 3 digits for milliseconds
        filename = f'face_capture_{timestamp}.{"png" if is_png else "jpg" if is_jpeg else "png"}'
        filepath = os.path.join(BASE_DIR, 'static', 'captured_faces', filename)
        
        # Decode and save image
        with open(filepath, 'wb') as f:
            f.write(base64.b64decode(image_data))
        
        return jsonify({
            'success': True, 
            'filename': filename,
            'url': f'/static/captured_faces/{filename}'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/static/captured_faces/<filename>')
def serve_captured_face(filename):
    return send_from_directory(os.path.join(BASE_DIR, 'static', 'captured_faces'), filename)

# Legacy fallback people (used only if people.json empty)
FALLBACK_PEOPLE = {
    'asad': {
        'name': 'Asad',
        'image': 'static/reference_faces/asad.jpg',
        'id': 'asad'
    },
    'ghani': {
        'name': 'Ghani', 
        'image': 'static/reference_faces/ghani.jpg',
        'id': 'ghani'
    }
}

def load_attendance_log():
    try:
        with open('attendance_log.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_attendance_log(log):
    atomic_write_json('attendance_log.json', log)

@app.route('/mark-attendance', methods=['POST'])
def mark_attendance():
    try:
        data = request.get_json()
        person_id = data['person_id']
        
        people = load_people() or FALLBACK_PEOPLE
        if person_id not in people:
            return jsonify({'success': False, 'error': 'Unknown person'})
        
        # Load existing log
        attendance_log = load_attendance_log()
        
        # Check if already marked today
        today = date.today().isoformat()
        already_marked = any(
            entry['person_id'] == person_id and entry['date'] == today 
            for entry in attendance_log
        )
        
        if already_marked:
            return jsonify({
                'success': False, 
                'message': f'{people[person_id]["name"]} already marked present today'
            })
        
        # Add new attendance entry
        entry = {
            'person_id': person_id,
            'name': people[person_id]['name'],
            'date': today,
            'time': datetime.now().strftime('%H:%M:%S'),
            'timestamp': datetime.now().isoformat()
        }
        
        attendance_log.append(entry)
        save_attendance_log(attendance_log)
        
        return jsonify({
            'success': True,
            'message': f'✅ {people[person_id]["name"]} marked present!',
            'entry': entry
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/attendance')
def attendance():
    attendance_log = load_attendance_log()
    # Group by date
    by_date = {}
    for entry in attendance_log:
        date_key = entry['date']
        if date_key not in by_date:
            by_date[date_key] = []
        by_date[date_key].append(entry)
    
    # Get today's date
    today = date.today().isoformat()
    today_attendance = by_date.get(today, [])
    
    return render_template('attendance.html', 
                         attendance_log=attendance_log, 
                         by_date=by_date, 
                         people=(load_people() or FALLBACK_PEOPLE),
                         today=today,
                         today_attendance=today_attendance)

@app.route('/get-people')
def get_people():
    people = load_people() or FALLBACK_PEOPLE
    # enrich with image URL, falling back to reference_faces/<id>.{jpg,png}
    enriched = {}
    for pid, info in people.items():
        image_path = info.get('photo')
        if not image_path:
            # try jpg first then png
            jpg_path = os.path.join(BASE_DIR, 'static', 'reference_faces', f'{pid}.jpg')
            png_path = os.path.join(BASE_DIR, 'static', 'reference_faces', f'{pid}.png')
            if os.path.exists(jpg_path):
                image_path = os.path.join('reference_faces', f'{pid}.jpg')
            elif os.path.exists(png_path):
                image_path = os.path.join('reference_faces', f'{pid}.png')
        enriched[pid] = {
            'name': info.get('name', pid),
            'image': ("/static/" + image_path.replace('\\','/')) if image_path else None,
            'id': pid
        }
    return jsonify(enriched)

# Self-registration (simple form using existing registration.html)
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        person_id = (request.form.get('person_id') or '').lower().strip()
        name = (request.form.get('name') or '').strip()
        photo_data = (request.form.get('photo') or '').strip()

        if not person_id or not name:
            return render_template('registration.html', error='❌ ID and Name are required', form=request.form, people=load_people())

        people = load_people()
        if person_id in people:
            return render_template('registration.html', error='⚠️ User ID already exists', form=request.form, people=people)

        photo_filename = None
        if photo_data.startswith('data:image'):
            try:
                header, base64data = photo_data.split(',', 1)
                img_bytes = base64.b64decode(base64data)
                filename = f"{person_id}.png"
                filepath = os.path.join(BASE_DIR, 'static', 'photos', filename)
                with open(filepath, 'wb') as f:
                    f.write(img_bytes)
                photo_filename = os.path.join('photos', filename)
            except Exception as e:
                return render_template('registration.html', error='❌ Failed to save photo on server.', form=request.form, people=load_people())

        people[person_id] = {'name': name, 'photo': photo_filename}
        atomic_write_json(PEOPLE_FILE, people)
        return render_template('registration.html', success='✅ Registered Successfully!', person_id=person_id, name=name, photo=photo_filename, people=people)

    return render_template('registration.html', people=load_people())

@app.route('/gallery')
def gallery():
    # Get list of captured images
    captured_dir = os.path.join(BASE_DIR, 'static', 'captured_faces')
    if os.path.exists(captured_dir):
        images = [f for f in os.listdir(captured_dir) if f.endswith('.png')]
        images.sort(reverse=True)  # Show newest first
    else:
        images = []
    return render_template('gallery.html', images=images)

@app.route('/submit', methods=['POST'])
def submit_form():
    # Get form data
    name = request.form.get('name')
    phone = request.form.get('phone')
    email = request.form.get('email')
    address = request.form.get('address')
    checkbox = request.form.get('checkbox')
    
    # Process the data (you can add your logic here)
    return render_template('result.html', 
                         name=name, 
                         phone=phone, 
                         email=email, 
                         address=address, 
                         checkbox_checked=checkbox is not None)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)