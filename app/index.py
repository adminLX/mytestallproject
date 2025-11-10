import os

from flask import render_template
from app import app
@app.route('/index')
def myindex():
    template_path = os.path.join(app.root_path, 'templates', 'index.html')
    print(f"Template path: {template_path}")
    if os.path.exists(template_path):
        print("Template file exists.")
    else:
        print("Template file does not exist.")
    return render_template('index.html')