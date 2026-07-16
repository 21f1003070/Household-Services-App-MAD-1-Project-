from flask import Flask,render_template,request, redirect, url_for, flash
from flask import current_app as app #Alias for current running app
from .models import *
import datetime
from werkzeug.utils import secure_filename


@app.route("/")
def home():
    return render_template("index.html")

    
@app.route("/login", methods = ["GET", "POST"])      # login URL
def login():
    if request.method == "POST":
        Role = request.form.get("Role")
        uname = request.form.get("name")
        Password = request.form.get("password")
        user = Login.query.filter_by(user_name = uname, password = Password, role = Role).first()            
        if user:
            if Role == "Admin":
                return render_template("admin_db.html", user_name = uname, role = Role, professionals=Professionals.query.all(), customers=Customers.query.all(),services=Services.query.all(), service_requests=Service_Requests.query.all())
            
            elif Role == "Professional":
                professional = Professionals.query.filter_by(user_name = uname).first()
                if professional.flagged==True:
                    return render_template("Login.html", msg = "Your account has been blocked by the Admin. For any queries, contact household-support@gmail.com.")
                else:
                    return render_template("service_professional_dashboard.html",professional=professional,service_requests=Service_Requests.query.filter_by(professional_name=professional.company_name)) #influencer_id = professional.professional_id, role = Role)

            elif Role == "Customer":
                customer = Customers.query.filter_by(user_name = uname).first()
                professionals=Professionals.query.filter_by(status='Approved',flagged=False, pincode=customer.pincode).all()
                services=Services.query.all()
                if customer.flagged== True:
                    return render_template("Login.html", msg = "Your account has been blocked by the Admin. For any queries, contact household-support@gmail.com.")
                return render_template("customer_dashboard.html",customer=customer,services=services,professionals=professionals,service_requests=Service_Requests.query.filter_by(customer_name=customer.full_name)) #sponsor_id = customer.customer_id, role = Role)

            return render_template("Login.html", msg = "Please select a correct login type.")
        
        return render_template("Login.html", msg = "Login type,username or password is wrong.")

    return render_template("Login.html")


@app.route("/register", methods = ["GET", "POST"])
def registration():
    return render_template('Signup.html')


@app.route("/company-register/", methods = ["GET", "POST"])      # registration URL for service professionals
def company_register():
    if request.method == "POST":
        services=Services.query.all()
        name = request.form.get("name")
        uname = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        type = request.form.get("type")
        experience = request.form.get("experience")
        pin = request.form.get("pincode")
        contact = request.form.get("contact")
        service_id=request.form.get("service")
        file=request.files["upload_profile"]
        url=""
        if file.filename:
            file_name=secure_filename(file.filename)  #Verification of the file is done
            url='./static/'+name+"_"+file_name
            file.save(url)

        if password != confirm_password:
            return render_template("service_professional_registration.html", msg = "Passwords are not matching. Kindly check & re-enter.")

        user = Login.query.filter_by(user_name = uname).first() 
        
        if not user:
            new_login = Login(user_name = uname, password = password, role = "Professional")
            new_user = Professionals(user_name = uname, company_name = name, experience = experience,pincode=pin,service_id=service_id, service_type=type, contact_no=contact,profile_doc=url, flagged = False)

            db.session.add(new_user)
            db.session.add(new_login)
            db.session.commit()
            return render_template("Login.html", msg = "Registration Successful.Log in now.")
        
        return render_template("service_professional_registration.html",services=services, msg = "Sorry, Username already exists!! Choose a different username.")
    
    return render_template("service_professional_registration.html",services=Services.query.all())



@app.route("/customer-register/", methods = ["GET", "POST"])     # registration URL for customer
def customer_register():    
    if request.method == "POST":
        name = request.form.get("name")
        uname = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        pin = request.form.get("pincode")
        contact = request.form.get("contact")
        address = request.form.get("address")

        if password != confirm_password:
            return render_template("customer_registration.html", msg = "Passwords are not matching. Kindly check & re-enter.")

        user = Login.query.filter_by(user_name = uname).first() 
        if not user:
            new_login = Login(user_name = uname, password = password, role = "Customer")
            new_user = Customers(user_name = uname, full_name = name,address=address,pincode=pin,contact_no=contact, flagged = False)

            db.session.add(new_user)
            db.session.add(new_login)
            db.session.commit()
            return render_template("Login.html", msg = "Registration Successful. Log in now.")
        
        return render_template("customer_registration.html", msg = "Sorry, Username already exists!! Choose a different username.")
    
    return render_template("customer_registration.html")


@app.route('/logout')
def logout():
    return redirect(url_for('login'))


from .admin import *        # importing admin.py from backend
from .customer import *      # importing customer.py frpm backend
from .professionals import *   # importing professionals.py from backend
