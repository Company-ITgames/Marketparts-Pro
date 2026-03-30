from flask import Flask, render_template, request, redirect
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

items = []
messages = []

# Головна сторінка
@app.route('/')
def index():
    return render_template('index.html', items=items, messages=messages)

# Додати товар
@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    price = request.form['price']
    file = request.files['image']

    filename = file.filename
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    items.append({
        'title': title,
        'price': price,
        'image': filepath
    })

    return redirect('/')

# Відправити повідомлення
@app.route('/send', methods=['POST'])
def send():
    msg = request.form['msg']
    messages.append(msg)
    return redirect('/')

app.run(debug=True)



