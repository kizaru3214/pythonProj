from flask import Flask, render_template, request, jsonify, send_file
import os
from datetime import datetime
import base64

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'photos'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('Login.html')

@app.route('/register')
def register():
    return render_template('Register.html')

@app.route('/student')
def student():
    return render_template('student.html')

# Upload photo endpoint
@app.route('/upload-photo', methods=['POST'])
def upload_photo():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'message': 'No data received'}), 400
        
        idno = data.get('idno')
        photoData = data.get('photoData')
        
        if not photoData or not idno:
            return jsonify({'success': False, 'message': 'Missing data'}), 400
        
        # Remove the data:image/jpeg;base64, prefix
        if 'data:image' in photoData:
            base64_data = photoData.split(',')[1]
        else:
            base64_data = photoData
        
        # Decode and save
        try:
            image_data = base64.b64decode(base64_data)
        except Exception as e:
            return jsonify({'success': False, 'message': f'Base64 decode error: {str(e)}'}), 400
        
        filename = f"{idno}.jpg"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        with open(filepath, 'wb') as f:
            f.write(image_data)
        
        print(f"Photo saved: {filepath}")
        
        return jsonify({
            'success': True,
            'message': 'Photo uploaded successfully',
            'photoUrl': f'/photos/{filename}'
        })
    except Exception as e:
        print(f"Upload error: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

# Get photo endpoint
@app.route('/get-photo/<idno>')
def get_photo(idno):
    try:
        filename = f"{idno}.jpg"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if os.path.exists(filepath):
            return send_file(filepath, mimetype='image/jpeg')
        else:
            return jsonify({'error': 'Photo not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Save student to database
@app.route('/save-student', methods=['POST'])
def save_student():
    try:
        data = request.get_json()
        idno = data.get('idno')
        lastname = data.get('lastname')
        firstname = data.get('firstname')
        course = data.get('course')
        level = data.get('level')
        
        # Save to database here if you have one
        
        return jsonify({
            'success': True,
            'message': 'Student saved successfully'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)