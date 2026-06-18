from flask import Flask, make_response, request, render_template

app = Flask(__name__)

@app.route('/setcookie')
def set_cookie():
    resp = make_response("Cookie has been set!")
    resp.set_cookie('username','Person',max_age=360)
    return resp

@app.route('/getcookie')
def get_cookie():
    username =request.cookies.get('username')
    return f'Hello {username}'

@app.route('/delcookies')
def del_cookie():
    resp = make_response("Cookie has been deleted")
    resp.set_cookie('username','',expires=0)
    return resp

@app.route('/delcookie1')
def del_cookie1():
    resp = make_response("Cookie has been updated!")
    resp.delete_cookie('username')
    return resp

@app.route('/')
def index():
    return render_template('cookies.html')

if __name__ == '__main__':
    app.run(debug=True)