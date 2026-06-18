from flask import Flask, render_template,request
from form import NameForm
from flask_mail import Mail,Message

app = Flask(__name__)
app.secret_key="what"

@app.route('/',methods=['GET','POST'])
def home():
    form = NameForm()
    if form.validate_on_submit():
        name = form.name.data
        return f'Hello, {name}!'
    return render_template('index.html', form=form)

# @app.route('/',methods=['GET','POST'])
# def home():
#     if request.method == 'POST':
#         name = request.form['name']
#         return f'Hello, {name}!'
#     return render_template('index.html')
#     # return 'Hello, Rajin!'
#     # return render_template('index.html')

# @app.route('/greet')
# def greet():
#     name=request.args.get('name','Guest')
#     return f'Hello, {name}!'

# if __name__ == '__main__':
#     app.run(debug=True,port=5000)

# @app.route('/',methods=['GET','POST'])
# def home():
#     error=None

#     if request.method =='POST':
#         name=request.form['name'].strip()

#         if not name:
#             error = "Name cannot be empty"
#         else:
#             return f"Hello, {name}!"
#     return render_template('index.html', error=error)

if __name__ == '__main__':
   app.run(debug=True,port=5000)