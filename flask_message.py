from flask import Flask, render_template, flash,redirect, url_for, redirect, request

app = Flask(__name__)
app.secret_key = 'something'

@app.route('/', methods = ['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form.get('username')

        if username:
            flash(f'Welcome {username}!')
            flash(f'Good Morning, {username}!')
            return redirect(url_for('index'))
        else:
            flash(f'Please enter your name!')

    return render_template("flash_message.html")
    
if __name__ == '__main__':
    app.run(debug=True)