from flask import Flask, request, send_from_directory
from flask_cors import CORS
import json
import os

app = Flask(__name__, static_folder='.', static_url_path='')

# Enable CORS
CORS(app)

# Serve static files (track.html)
@app.route('/', defaults={'path': 'track.html'})
@app.route('/<path:path>')
def serve_static(path):
    if path != "track.html" and not os.path.exists(path):
        path = 'track.html'  # Default to track.html
    return send_from_directory('.', path)

# POST /log (original)
@app.route('/log', methods=['POST', 'OPTIONS'])
def log_post():
    if request.method == 'OPTIONS':
        return '', 200
    data = request.get_json() or {}
    print('POST hit:', data)
    with open('locations.log', 'a') as f:
        f.write(json.dumps(data) + '\n')
    return '', 200

# GET /log (image beacon fallback)
@app.route('/log')
def log_get():
    data = request.args.to_dict()
    print('GET hit:', data)
    with open('locations.log', 'a') as f:
        f.write(json.dumps(data) + '\n')
    return '', 200  # Empty response (or 1x1 gif)

if __name__ == '__main__':
    print("Server starting on http://0.0.0.0:3000")
    app.run(host='0.0.0.0', port=3000, debug=True)
