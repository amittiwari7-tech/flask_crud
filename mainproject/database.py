from flask_mysqldb import MySQL

mysql = MySQL()

def init_db(app):
  
    app.config['MYSQL_HOST'] ='shinkansen.proxy.rlwy.net'
    app.config['MYSQL_USER'] ='root'
    app.config['MYSQL_PASSWORD'] ='SurMIHQiOhSFVzmSjxGuOTHaTJUNdwTg'
    app.config['MYSQL_PORT'] =3306
    app.config['MYSQL_DB'] ='railway'
    
    mysql.init_app(app)
    
    
    
  