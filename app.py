import os
from flask import Flask, request, redirect, session, render_template_string
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
app=Flask(__name__)
app.config['SECRET_KEY']=os.environ.get('SECRET_KEY','demo-only-change-this')
app.config['SQLALCHEMY_DATABASE_URI']=os.environ.get('DATABASE_URL','sqlite:///demo.db').replace('postgres://','postgresql://',1)
db=SQLAlchemy(app)
class User(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 email=db.Column(db.String(120),unique=True,nullable=False)
 password=db.Column(db.String(255),nullable=False)
class Consult(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 user_id=db.Column(db.Integer,nullable=False)
 complaint=db.Column(db.Text,nullable=False)
 status=db.Column(db.String(30),default='Menunggu')
page="""<!doctype html><html><meta name=viewport content="width=device-width"><style>body{font:16px Arial;background:#eaf7f5;color:#174c48;max-width:600px;margin:auto;padding:20px}section{background:white;padding:20px;border-radius:15px}input,textarea,button{box-sizing:border-box;width:100%;padding:12px;margin:6px 0}button{background:#087f72;color:white;border:0}</style><h1>SehatCloud</h1><section><h2>{{ title }}</h2>{% if error %}<p>{{ error }}</p>{% endif %}{{ content|safe }}</section></html>"""
def show(title,content,error=''):return render_template_string(page,title=title,content=content,error=error)
@app.route('/',methods=['GET','POST'])
def index():
 error=''
 if request.method=='POST':
  email=request.form['email'].strip(); pw=request.form['password']
  u=User.query.filter_by(email=email).first()
  if request.form['action']=='Daftar':
   if not email or len(pw)<8 or u:error='Email sudah digunakan atau kata sandi kurang dari 8 karakter.'
   else:
    u=User(email=email,password=generate_password_hash(pw));db.session.add(u);db.session.commit()
  if not error and u and check_password_hash(u.password,pw):
   session.clear();session['uid']=u.id;return redirect('/konsultasi')
  if not error:error='Email atau kata sandi salah.'
 return show('Masuk / Daftar','<form method=post><input name=email type=email placeholder=Email required><input name=password type=password placeholder="Kata sandi" required><button name=action value=Masuk>Masuk</button><button name=action value=Daftar>Daftar</button></form>',error)
@app.route('/konsultasi',methods=['GET','POST'])
def konsultasi():
 if not session.get('uid'):return redirect('/')
 if request.method=='POST' and request.form['complaint'].strip():
  db.session.add(Consult(user_id=session['uid'],complaint=request.form['complaint']));db.session.commit()
 items=Consult.query.filter_by(user_id=session['uid']).all()
 from markupsafe import escape
 return show('Konsultasi pasien','<form method=post><textarea name=complaint placeholder=Keluhan required></textarea><button>Kirim</button></form>'+''.join('<p>'+str(escape(x.complaint))+' — '+str(escape(x.status))+'</p>' for x in items)+'<a href=/keluar>Keluar</a>')
@app.route('/keluar')
def keluar():
 session.clear();return redirect('/')
if __name__=='__main__':
 with app.app_context():db.create_all()
 app.run(debug=True)
