from flask import Flask, request, jsonify
import flask
app= Flask(__name__)

@app.route("/api",methods=['GET'])
def hello_world():
    d={}
    d['Query']=str(request.args['Query'])
    return jsonify(d)
if __name__=='__main__':
    app.run(port=8000)