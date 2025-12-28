from flask import Flask, render_template
import os
import json
import datetime

app = Flask(__name__)

# File to store counter data
COUNTER_FILE = 'data/counter.json'

def read_counter():
    """Read the current counter value from file"""
    try:
        with open(COUNTER_FILE, 'r') as f:
            data = json.load(f)
            return data.get('count', 0)
    except (FileNotFoundError, json.JSONDecodeError):
        return 0

def write_counter(count):
    """Write the counter value to file"""
    # Ensure data directory exists
    os.makedirs(os.path.dirname(COUNTER_FILE), exist_ok=True)
    
    with open(COUNTER_FILE, 'w') as f:
        json.dump({'count': count}, f)

@app.route('/')
def home():
    """Home page with counter"""
    current_count = read_counter()
    new_count = current_count + 1
    write_counter(new_count)
    
    # Get current time and hostname
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    return render_template('index.html', 
                          count=new_count,
                          time=current_time,
                          hostname=os.uname().nodename)

@app.route('/health')
def health():
    """Health check endpoint for Docker"""
    return {'status': 'healthy', 
            'service': 'python-web-app',
            'timestamp': datetime.datetime.now().isoformat()}

@app.route('/reset')
def reset():
    """Reset the counter to zero"""
    write_counter(0)
    return {'message': 'Counter reset to 0', 
            'timestamp': datetime.datetime.now().isoformat()}

if __name__ == '__main__':
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    print("🚀 Starting Python Flask Application...")
    print("📡 Server will be available at: http://localhost:5000")
    print("🏥 Health check at: http://localhost:5000/health")
    app.run(host='0.0.0.0', port=5000, debug=True)
