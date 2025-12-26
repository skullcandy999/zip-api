from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import zipfile
import io
import base64
import requests

app = Flask(__name__)
CORS(app)

@app.route('/ping', methods=['GET'])
def ping():
    return 'pong'

@app.route('/create-zip', methods=['POST'])
def create_zip():
    """
    Prima slike i vraća ZIP fajl.
    
    Body format:
    {
        "images": [
            {"filename": "image1.jpg", "data": "base64_string"},
            {"filename": "image2.jpg", "url": "https://..."}
        ]
    }
    """
    try:
        data = request.json
        images = data.get('images', [])
        
        if not images:
            return jsonify({'error': 'No images provided'}), 400
        
        # Kreiraj ZIP u memoriji
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for i, img in enumerate(images):
                filename = img.get('filename', f'image_{i}.jpg')
                
                # Ako ima base64 data
                if 'data' in img:
                    image_data = base64.b64decode(img['data'])
                    zip_file.writestr(filename, image_data)
                
                # Ako ima URL
                elif 'url' in img:
                    try:
                        response = requests.get(img['url'], timeout=30)
                        if response.status_code == 200:
                            zip_file.writestr(filename, response.content)
                    except Exception as e:
                        print(f"Error downloading {img['url']}: {e}")
                        continue
        
        zip_buffer.seek(0)
        
        return send_file(
            zip_buffer,
            mimetype='application/zip',
            as_attachment=True,
            download_name='images.zip'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/create-zip-from-urls', methods=['POST'])
def create_zip_from_urls():
    """
    Prima samo URL-ove slika i vraća ZIP.
    
    Body format:
    {
        "urls": [
            {"url": "https://...", "filename": "image1.jpg"},
            {"url": "https://...", "filename": "image2.jpg"}
        ]
    }
    """
    try:
        data = request.json
        urls = data.get('urls', [])
        
        if not urls:
            return jsonify({'error': 'No URLs provided'}), 400
        
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for i, item in enumerate(urls):
                url = item.get('url')
                filename = item.get('filename', f'image_{i}.jpg')
                
                if not url:
                    continue
                
                try:
                    response = requests.get(url, timeout=30)
                    if response.status_code == 200:
                        zip_file.writestr(filename, response.content)
                except Exception as e:
                    print(f"Error downloading {url}: {e}")
                    continue
        
        zip_buffer.seek(0)
        
        return send_file(
            zip_buffer,
            mimetype='application/zip',
            as_attachment=True,
            download_name='images.zip'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
