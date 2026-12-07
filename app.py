from flask import Flask,render_template,request,session , redirect
from database.utilsDB import AuthenticationQueries
from database.auth import generateHashPassword,verifyHashPassword
import os 
from dotenv import load_dotenv


load_dotenv()

app = Flask(__name__)
app.secret_key=os.getenv("SECRET_KEY")


@app.route('/')
def home():
    return "Welcome to Student Portal!"

@app.route("/register", methods = ["GET" , "POST"])

def register():
    if request.method == "GET":
        return render_template("register.html")
    
    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        user = AuthenticationQueries.getUserData(email)

        if user: 
            return "This email is already registered"

        hashed_password = generateHashPassword(password)

        result = AuthenticationQueries.createUserAccount(
            name,email,hashed_password
        )

        print("registration result",result)
        
        return result

    return render_template("register.html")


@app.route("/login",methods = ["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template("login.html")

    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')

        user = AuthenticationQueries.getUserData(email = email)

        if not user:
            return "Invalid email or password"

        hash_password = user.get('hashpassword')

        status = verifyHashPassword(password=password,hash_password=hash_password)

        if not status:
            return "Invalid email or password"


        session.clear()

        session["userid"] = user["userid"]
        session["name"] = user["name"]
        session["email"] = user["email"]
        session["role"] = user["role"]

    
        return redirect("/dashboard")



@app.route("/dashboard")
def dashboard():

    if "userid" not in session:
        return redirect("/login")

    return render_template('dashboard.html')


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == '__main__':
    app.run(debug=True)
