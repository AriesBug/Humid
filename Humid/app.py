from flask import Flask, render_template, jsonify
import serial
import json

app = Flask(__name__)

# CHANGE this to your port
arduino = serial.Serial('COM3', 9600, timeout=1)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data')
def data():
    if arduino.in_waiting:
        line = arduino.readline().decode().strip()
        try:
            data = json.loads(line)
            return jsonify(data)
        except:
            return jsonify({"humidity": None, "temp": None})
    return jsonify({"humidity": None, "temp": None})

if __name__ == '__main__':
    app.run(debug=True)