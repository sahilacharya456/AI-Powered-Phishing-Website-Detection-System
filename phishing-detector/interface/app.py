# import sys
# import os
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# from flask import Flask, render_template, request
# from interface.predict import predict_url  # this file exists

# app = Flask(__name__)

# @app.route('/', methods=['GET', 'POST'])
# def index():
#     result = None
#     if request.method == 'POST':
#         url = request.form['url']
#         result = predict_url(url)
#     return render_template('index.html', result=result)

# if __name__ == '__main__':
#     app.run(debug=True)





import sys
import os
from flask import Flask, render_template, request

# Add project root to sys.path to import modules cleanly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import the upgraded prediction function
from interface.predict import predict_url

# Initialize Flask app
app = Flask(__name__)

# Define homepage route
@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        url = request.form.get('url')
        if url:
            result = predict_url(url)
    return render_template('index.html', result=result)

# Run the Flask app
if __name__ == '__main__':
    app.run(debug=True)
