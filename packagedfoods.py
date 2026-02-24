# import flask 

from flask import  *

import pymysql

import os 


# initialize the app

app = Flask(__name__)
# configur the upload folder

app.config ["UPLOAD_FOLDER"] = "static/images"

# define your route/endpoint

@app.route("/api/signup" , methods= ["POST"])
# define fuction to signup
def signup():
    # get user inputs from the form
    username = request.form["username"]
    email= request.form [ "email"]
    password= request.form["password"]
    phone= request.form["phone"]

    # print the user info in terminal
    print("our username is ", username)
    print("our email is ", email)
    print("our password is ", password)
    print("our phone is ", phone)

    # establish connection to database
    connection = pymysql.connect(host="localhost", user="root", password="", database="higgssokogarden")

   # define your cursor
    cursor = connection.cursor()


    # define sql to insert
    sql= "insert into users (username, email, password, phone) values(%s, %s,%s,%s)"

    # define your data
    # NB: its the user inputs from step three 
    data = (username , email, password, phone)


    # execute/run query
    cursor.execute (sql, data)


    # save changes/commit
    connection.commit()
    # return response to the username
    return jsonify ({"message": "signup successful"})


# signin/login
# define your route/endpoint
@app.route ("/api/signin", methods= ["POST"])
# define signinfunction
def signin() :
    # get user information from the form
    email = request.form ["email"] 
    password= request.form ["password"] 
    #  establish a connection to database
    connection= pymysql.connect( host="localhost" , user="root", password="",     database="higgssokogarden")
    #  define your cursor 
    cursor= connection.cursor(pymysql.cursors.DictCursor)
    #  define the sql to select
    sql= "select *  from users where email=%s and password =%s"

    # define your data
    # NB: its user inputs from steps three 
    data= (email, password)
    #run/execute query 
    cursor.execute (sql,data)
    #  check if user exist

    # if user does not exist we get zero count
    
    # if user exists we get one row count 

    if cursor.rowcount == 0:
        return jsonify ({"message" :"login failed"})
    else:
    # #fetch the user 
        user= cursor.fetchone ()
        return jsonify ({"message": "login success", "user":user})
        
# add products 
#  define your route/endpoint 
@app.route ("/api/addproduct", methods= ["POST"])
# define function 
def addproducts():
    # get products inputs from form 
    product_name= request.form ["product_name"]
    product_description= request.form ["product_description"]
    product_cost=       request.form ["product_cost"]
    product_photo= request.files ["product_photo"]

    # create filename
    filename = product_photo.filename
    # specify where the image will be saved 
    photopath = os.path.join(app.config["UPLOAD_FOLDER"],filename) 

    # save the photo 
    product_photo.save(photopath)

    # establish connection 
    connection = pymysql.connect(host= "localhost" , user= "root", password= "", database= "higgssokogarden")
    # define your cursor 
    cursor= connection.cursor()
    # define sql to insert 
    sql= "insert into products_details (product_name, product_description , product_cost, product_photo) values(%s, %s, %s, %s)"
    # define your data 
    data= (product_name , product_description , product_cost , filename)
    # run/execute query 
    cursor.execute (sql, data)
    # save/commit changes
    connection.commit()
    # return responseto the user 
    return jsonify ({"message": "product added successful"})

# Get/fetch products 
# define your route/endpont 
@app.route ("/api/getproducts" )
# def your function 
def getproducts() :
    # connection to database 
    connection = pymysql.connect (host= "localhost" , user= "root", password="", database="higgssokogarden")
    # define your cursor 
    cursor= connection.cursor(pymysql.cursors.DictCursor)
    # define sql toselect
    sql= "select * from products_details "

    # execute/ run query 
    cursor.execute(sql)
    # fetch all products 
    allproducts= cursor.fetchall()
    return jsonify(allproducts)

# addpackaged foods 
# define your endpoint/route 
@app.route("/api/packagedfoods", methods= ["POST"])
# define your function 
def packagedfoods():
    # get user inputs
    name= request.form ["name"]
    brand= request.form ["brand"]
    weight= request.form ["weight"]
    unit= request.form ["unit"]
    expirydate= request.form ["expirydate"]
    price= request.form["price"]
    stock= request.form ["stock"]
    photo= request.files ["photo"]


    # create filename
    filename =photo.filename
    # specify where the image will be saved 
    photopath = os.path.join(app.config["UPLOAD_FOLDER"],filename) 

    # save the photo 
    photo.save(photopath)

    # establish connection 
    connection = pymysql.connect(host= "localhost" , user= "root", password= "", database= "higgssokogarden")
    # define your ursor 
    cursor= connection.cursor()
    # define sql to insert 
    sql= "insert into packagedfoods (name,brand,weight,unit,expirydate,price,stock,photo) values(%s,%s,%s,%s,%s,%s,%s,%s)"
    # define your data 
    data= (name, brand, weight, unit,expirydate, price, stock,photo)
    # execute/run query 
    cursor.execute(sql,data)
    # save changes 
    connection.commit()
    # return response 
    return jsonify({"message":"added successful"})























# run the app
app.run(debug= True)