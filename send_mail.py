from flask import Flask, render_template,request
from form import NameForm
from flask_mail import Mail,Message

app = Flask(__name__)
app.secret_key="what"

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT']=587
app.config['MAIL_USE_TLS']=True
app.config['MAIL_USERNAME']= 'rajin.242026@ncit.edu.np'
app.config['MAIL_PASSWORD']= 'xlvo melo pitc nhqn'
app.config['MAIL_DEFAULT_SENDER']='rajin.242026@gmail.com'

mail=Mail(app)

@app.route('/')
def Welcome():
   return f'Welcome'

@app.route('/send')
def send_email():
   msg= Message(
      subject="REGARDING YOUR CAR WARRANTY PAYMENT",
      recipients=['prabesh.242049@ncit.edu.np','manish.450@gmail.comvv'],
      body='HELLO, your car warranty has expired and we would like to help help you make payment for it you can send the payment at prabesh.242049@ncit.edu.np'
   )

   mail.send(msg)
   return 'Email has been sent'

if __name__== '__main__':
    app.run(debug=True)