from flask import Flask, request, jsonify, send_file
from flask_cors import CORS, cross_origin
import os
import shutil
import uuid
from downloader import download_video
from extractor import extract_frames
from converter import create_pdf, create_ppt

app = Flask(__name__)
# Allow CORS for all domains on all routes for simplicity in dev, or restrict to frontend URL
CORS(app, resources={r"/api/*": {"origins": "*"}})

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOADS_DIR = os.path.join(BASE_DIR, 'downloads')
OUTPUT_DIR = os.path.join(BASE_DIR, 'outputs')

for d in [DOWNLOADS_DIR, OUTPUT_DIR]:
    if not os.path.exists(d):
        os.makedirs(d)

@app.route('/api/process', methods=['POST', 'OPTIONS'])
@cross_origin()
def process_video():
    if request.method == 'OPTIONS':
        return jsonify({'status': 'ok'})
        
    data = request.json
    url = data.get('url')
    interval = data.get('interval', 5)
    
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    
    try:
        # Create a unique session ID
        session_id = str(uuid.uuid4())
        session_dir = os.path.join(DOWNLOADS_DIR, session_id)
        os.makedirs(session_dir)
        
        # 1. Download Video
        video_path, title = download_video(url, session_dir)
        
        # 2. Extract Frames
        frames_dir = os.path.join(session_dir, 'frames')
        frames = extract_frames(video_path, frames_dir, interval=int(interval))
        
        if not frames:
             return jsonify({'error': 'No frames extracted'}), 500

        # 3. Convert
        pdf_filename = f"{session_id}.pdf"
        ppt_filename = f"{session_id}.pptx"
        
        pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)
        ppt_path = os.path.join(OUTPUT_DIR, ppt_filename)
        
        create_pdf(frames, pdf_path)
        create_ppt(frames, ppt_path)
        
        # Cleanup session dir (optional, maybe keep for debugging for now)
        # shutil.rmtree(session_dir)
        
        return jsonify({
            'message': 'Processing complete',
            'title': title,
            'pdf_url': f'/api/download/{pdf_filename}',
            'ppt_url': f'/api/download/{ppt_filename}'
        })
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/<filename>', methods=['GET'])
@cross_origin()
def download_file(filename):
    file_path = os.path.join(OUTPUT_DIR, filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return jsonify({'error': 'File not found'}), 404

@app.route('/api/health', methods=['GET'])
@cross_origin()
def health_check():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
