from flask import Flask, jsonify
import datetime
import socket


app = Flask(__name__)


@app.route('/api/v1/info')

def info():
    return jsonify({
    	'time': datetime.datetime.now().strftime("%I:%M:%S:%p  on %B %d, %Y"),
    	'hostname': socket.gethostname(),
        'message': 'You are doing great, little human! <3',
        'deployed_on': 'kubernetes'
    })

@app.route('/api/v1/healthz')
def health():
	# Do an actual check here
    return jsonify({'status': 'up'}), 200

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

@app.route('/')
def home():
    return "Hello from Python Kubernetes Demo!"


@app.route('/api/v1/update')

def update():
    return jsonify({'message': 'There is a new change in the code required to be deployed'}), 200

if __name__ == '__main__':

    app.run(host="0.0.0.0",port=5000)

