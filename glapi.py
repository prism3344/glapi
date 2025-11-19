from flask import Flask, request, jsonify

com = []

app = Flask(__name__)

@app.route('/commend', methods=['POST'])
def come():
    data = request.get_json()
    commend = data.get('comm')
    base = {'comm': commend}
    com.append(base)

@app.route('/commend', methods=['GET'])
def comeget():
    return jsonify(com)


