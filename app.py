from flask import Flask, request, jsonify, render_template
import os
app= Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api",methods=['GET'])
def hello_world():
    d={}
    d['Query']=str(request.args['Query'])
    return jsonify(d)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port)