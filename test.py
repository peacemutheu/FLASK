# import flask 
from flask import *

# initialize the app 
app = Flask(__name__)

# define tour route/endpoint 
@app.route("/api/home")
# define a function 
def home () :
    return  jsonify({"message" : "welcome home"})

# products 
@app.route("/api/products")
def products ():
    return jsonify({"message":"welcome to products" })

#services
@app.route("/api/services")
def services() :
    return jsonify({"message" : "welcome to services"})


#contact
@app.route("/api/contact")
def contact() :
    return jsonify({"message":"kindly contact us"})

# shaopping
@app.route("/api/shopping")
def shopping ():
    return jsonify({"messag":"feel free to shop with us"})

@app.route("/api/groceries")
def groceries():
    return jsonify({"message":"our groceries are very fresh and healthy"})

# addition 

@app.route ("/api/addition" ,  methods =["POST"])
def  addition() :
    num1= request.form["num1"]
    num2= request.form["num2"]
    answer=  int (num1) + int(num2)
    return jsonify({"sum" : answer})
 
# subtraction

@app.route ("/api/subtraction" ,  methods =["POST"])
def  subtration() :
    num1= request.form["num1"]
    num2= request.form["num2"]
    answer=  int (num1) - int(num2)
    return jsonify({"difference" : answer})
 
# multiplication
@app.route ("/api/multiplication" ,  methods =["POST"])
def  multiplication() :
    num1= request.form["num1"]
    num2= request.form["num2"]
    answer=  int (num1) + int(num2)
    return jsonify({"product" : answer})


@app.route ("/api/division" ,  methods =["POST"])
def  division() :
    num1= request.form["num1"]
    num2= request.form["num2"]
    answer=  int (num1) / int(num2)
    return jsonify({"sum" : answer})
    

    # simple interest

    @app.route ("/api/interest" , methods = ["POST"])
    def interest() :
        p = request.form ["p"]
        r = request.form ["r"]
        t = request.form ["t"]
        answer= int("p") * float ("r") * int("t")
        return jsonify({"interest" : answer})


 














# run the app
app.run(debug=True)






















































