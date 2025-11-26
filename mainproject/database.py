from flask_mysqldb import MySQL

mysql = MySQL()

def init_db(app):
  
    app.config['MYSQL_HOST'] ='mysql://root:SurMIHQiOhSFVzmSjxGuOTHaTJUNdwTg@shinkansen.proxy.rlwy.net:21876/railway'
    app.config['MYSQL_USER'] ='root'
    app.config['MYSQL_PASSWORD'] ='SurMIHQiOhSFVzmSjxGuOTHaTJUNdwTg'
    app.config['MYSQL_PORT'] =3306
    app.config['MYSQL_DB'] ='railway'
    
    mysql.init_app(app)
    
    
    
  