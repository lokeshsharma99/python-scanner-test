from flask import Flask, render_template_string
import requests
from Crypto.Cipher import AES
import yaml

app = Flask(__name__)

@app.route('/')
def home():
    template = '''
    <h1>Python Dependency Scanner Test Repository</h1>
    <p>This application uses deprecated and vulnerable dependencies.</p>
    <ul>
        <li>Flask: {{ flask_version }}</li>
        <li>Requests: {{ requests_version }}</li>
        <li>Jinja2: {{ jinja2_version }}</li>
        <li>PyCrypto: Available (deprecated)</li>
        <li>PyYAML: {{ yaml_version }}</li>
    </ul>
    '''
    
    import flask
    import jinja2
    
    return render_template_string(
        template,
        flask_version=flask.__version__,
        requests_version=requests.__version__,
        jinja2_version=jinja2.__version__,
        yaml_version=yaml.__version__
    )

@app.route('/test-crypto')
def test_crypto():
    # Example using deprecated PyCrypto
    key = b'Sixteen byte key'
    cipher = AES.new(key, AES.MODE_ECB)
    return "PyCrypto is working (but deprecated!)"

@app.route('/test-requests')
def test_requests():
    # Example using old requests version
    try:
        response = requests.get('https://api.github.com')
        return f"Requests working: Status {response.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
