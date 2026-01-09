import os
from flask import render_template,Flask,request,redirect
from werkzeug.utils import secure_filename

app = Flask(__name__)
folder = 'uploads'
app.config['folder'] = folder

os.makedirs(folder,exist_ok=True)

@app.route('/')
def basic():
    return render_template('cloud.html')

@app.route('/upload',methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "no file part"
    file = request.files['file']
    if file.filename == '':
        return "no selected file"
    if file:
        filename=secure_filename(file.filename)
        file.save(os.path.join(app.config['folder'],filename))
        return "file uploaded"
if __name__=='__main__':
    app.run(debug=True)