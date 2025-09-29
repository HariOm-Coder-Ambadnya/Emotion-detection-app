from flask import Flask, request, render_template, jsonify
from emotion_detector import emotion_predictor

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    text = request.form.get('text', '')
    
    result = emotion_predictor(text)
    
    if result["status"] != 200:
        return jsonify(result), 400
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
