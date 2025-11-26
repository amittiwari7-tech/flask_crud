from flask import Blueprint , url_for, request, render_template, current_app, redirect
from mainproject.database import mysql
import os

delegate_bp = Blueprint(
    "delegate",
    __name__,
    template_folder='templates',
    static_folder='static',
    static_url_path='/delegate/static'
)


@delegate_bp.route("/", methods=['GET'])
def showTable():
    cursor = mysql.connection.cursor()
    query = "Select * from taskdelegation"
    cursor.execute(query)
    fetchData = cursor.fetchall()
    cursor.close()
   
    return render_template('index.html', data=fetchData)


@delegate_bp.route("/submit", methods=['POST'])
def taskDelegate():
    upload_Folder = 'delegation/static/uploads'

    name = request.form.get('uname')
    desc = request.form.get('tname')
    date = request.form.get('date')
    file = request.files['u-image']

    allowed_Extension = {'png', 'jpeg', 'jpg'}
    fileType = file.content_type.rsplit("/")[1]

    if fileType not in allowed_Extension:
        print("Invalid file Format..")
        return redirect(url_for('delegate.showTable'))

    filename = file.filename
    filepath = os.path.join(current_app.root_path, upload_Folder)
    savepath = os.path.join(filepath, filename)
    file.save(savepath)

    cursor = mysql.connection.cursor()
    query = "INSERT INTO taskdelegation (Name, TaskDescription, userDate, Image) values (%s, %s, %s, %s)"
    cursor.execute(query, (name, desc, date, filename))
    mysql.connection.commit()
    cursor.close()

    return redirect(url_for('delegate.showTable'))


## update data in mysql

@delegate_bp.route("/update",methods=['POST','GET'])

def updateData():
    if request.method =='POST':
        
        upload_Folder = 'delegation/static/uploads'

        name = request.form.get('uname')
        id = request.form.get('id')
        desc = request.form.get('tname')
        date = request.form.get('date')
        file = request.files['u-image']
        
        #get Old Image 
         
        cursor = mysql.connection.cursor()
        sqlQuery = "Select * from taskdelegation Where ID =%s"
        cursor.execute(sqlQuery,(id,))
        data  = cursor.fetchone()
        old_Image = data[4] 
        

        if file and file.filename !="":
            filename = file.filename
        
            uploadPath = os.path.join(current_app.root_path,upload_Folder)
            savePath = os.path.join(uploadPath,filename)
            file.save(savePath)
         
        else:
            filename =old_Image
           
        cur = mysql.connection.cursor()
        
        
        query = "UPDATE taskdelegation Set Name =%s, TaskDescription=%s, userDate=%s, Image =%s where ID =%s"
        
        cur.execute(query,(name,desc,date,filename,id))
        mysql.connection.commit()
        cur.close()
        mysql.connection.close()
       
        return redirect(url_for('delegate.showTable'))
        
        


## delete Data From Data Base

@delegate_bp.route("/delete/<int:id>",methods=['POST','GET'])

def deleteData(id):
   cur = mysql.connection.cursor()
   
   query = "Delete From taskdelegation where ID =%s"
   
   cur.execute(query,(id,))
   mysql.connection.commit()
   cur.close()
   
   return redirect(url_for('delegate.showTable'))
    
