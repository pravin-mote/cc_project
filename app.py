from flask import Flask, request, redirect, session, send_from_directory
import os

app = Flask(__name__)
app.secret_key = "secret123"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

USERNAME = "admin"
PASSWORD = "1234"


@app.route('/')
def home():

    if 'user' in session:

        files = os.listdir(UPLOAD_FOLDER)

        file_links = ""

        for file in files:
            file_links += f'''
            <div class="file-card">
                📄 <a href="/uploads/{file}" target="_blank">{file}</a>

                <a href="/delete/{file}">
                    <button style="background:red; float:right;">
                        Delete
                    </button>
                </a>
            </div>
            '''

        return f'''
<!DOCTYPE html>
<html>
<head>
<title>My Cloud</title>

<style>

body {{
    background: #0f172a;
    color: white;
    font-family: Arial;
    margin: 0;
    padding: 0;
}}

.navbar {{
    background: #1e293b;
    padding: 20px;
    font-size: 24px;
    font-weight: bold;
}}

.container {{
    width: 80%;
    margin: auto;
    margin-top: 40px;
}}

.upload-box {{
    background: #1e293b;
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 30px;
}}

button {{
    background: #3b82f6;
    color: white;
    border: none;
    padding: 12px 20px;
    border-radius: 10px;
    cursor: pointer;
    font-size: 16px;
}}

button:hover {{
    background: #2563eb;
}}

.file-card {{
    background: #1e293b;
    padding: 15px;
    margin-top: 10px;
    border-radius: 10px;
}}

a {{
    color: #93c5fd;
    text-decoration: none;
}}

.logout {{
    float: right;
    font-size: 16px;
}}

</style>

</head>

<body>

<div class="navbar">
☁️ My Personal Cloud

<span class="logout">
<a href="/logout">Logout</a>
</span>
</div>

<div class="container">

<div class="upload-box">

<h2>Upload File</h2>

<form action="/upload" method="POST" enctype="multipart/form-data">

<input type="file" name="file" required>

<br><br>

<button type="submit">
Upload File
</button>

</form>

</div>

<h2>Your Files</h2>

{file_links}

</div>

</body>
</html>
'''

    return '''
<!DOCTYPE html>
<html>
<head>

<title>Login</title>

<style>

body{
    background:#0f172a;
    font-family:Arial;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}

.login-box{
    background:#1e293b;
    padding:40px;
    border-radius:15px;
    width:300px;
    text-align:center;
}

input{
    width:90%;
    padding:12px;
    margin-top:10px;
    border:none;
    border-radius:8px;
}

button{
    background:#3b82f6;
    color:white;
    border:none;
    padding:12px 20px;
    border-radius:10px;
    margin-top:20px;
    width:100%;
    cursor:pointer;
}

h1{
    color:white;
}

</style>

</head>

<body>

<div class="login-box">

<h1>☁️ Login</h1>

<form action="/login" method="post">

<input type="text" name="username" placeholder="Username">

<input type="password" name="password" placeholder="Password">

<button type="submit">Login</button>

</form>

</div>

</body>
</html>
'''


@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    if username == USERNAME and password == PASSWORD:
        session['user'] = username
        return redirect('/')

    return '''
    <h1 style="font-family:Arial;">Wrong Username or Password</h1>
    <a href="/">Try Again</a>
    '''


@app.route('/logout')
def logout():

    session.pop('user', None)
    return redirect('/')


@app.route('/upload', methods=['POST'])
def upload():

    if 'user' not in session:
        return redirect('/')

    if 'file' not in request.files:
        return "No file selected"

    file = request.files['file']

    if file.filename == '':
        return "Please choose a file"

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(filepath)

    return redirect('/')


@app.route('/uploads/<filename>')
def uploaded_file(filename):

    if 'user' not in session:
        return redirect('/')

    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/delete/<filename>')
def delete_file(filename):

    if 'user' not in session:
        return redirect('/')

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    if os.path.exists(filepath):
        os.remove(filepath)

    return redirect('/')


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)