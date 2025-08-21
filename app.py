# app.py
import sys
import subprocess
import os
import argparse  # Import the argparse module

# --- Dependency Installation ---
required_packages = ['Flask', 'pyOpenSSL']
# (Dependency installation code remains the same...)
for package in required_packages:
    try:
        __import__(package)
    except ImportError:
        print(f"'{package}' not found. Installing...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        except subprocess.CalledProcessError as e:
            print(f"Failed to install {package}. Please install it manually.", file=sys.stderr)
            sys.exit(1)

from flask import Flask, send_from_directory, abort

# --- Main Application ---
SERVE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT_NAME = os.path.basename(__file__)

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory(SERVE_DIR, 'index.html')

@app.route('/<path:path>')
def serve_files(path):
    if path == SCRIPT_NAME:
        abort(404)
    return send_from_directory(SERVE_DIR, path)

if __name__ == '__main__':
    # 1. Set up the argument parser
    parser = argparse.ArgumentParser(description="Run a Flask file server with ad-hoc HTTPS.")
    parser.add_argument('--host', default='127.0.0.1', help='The host to bind to (default: 127.0.0.1)')
    parser.add_argument('--port', type=int, default=5000, help='The port to listen on (default: 5000)')

    # 2. Parse the arguments from the command line
    args = parser.parse_args()

    # 3. Use the arguments to run the app
    print(f"Starting server on https://{args.host}:{args.port}")
    app.run(host=args.host, port=args.port, ssl_context='adhoc')