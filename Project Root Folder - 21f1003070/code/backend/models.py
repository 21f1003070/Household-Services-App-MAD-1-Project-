from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy() #Instance of SQLAlchemy


class Login(db.Model):
    __tablename__ = "user_login_details"
    user_name = db.Column(db.String,primary_key=True)
    password = db.Column(db.String, nullable = False)
    role = db.Column(db.String, nullable = False, default = "Customer")


class Customers(db.Model):
    __tablename__ = "customer_details"
    customer_id = db.Column(db.Integer, autoincrement = True, primary_key = True)
    user_name = db.Column(db.String, unique = True, nullable = False)
    full_name = db.Column(db.String, nullable = False)
    address = db.Column(db.String, nullable = False)
    contact_no=db.Column(db.Integer, nullable=False)
    pincode = db.Column(db.Integer, nullable = False)
    flagged = db.Column(db.Boolean, default = False,autoincrement=True)
        


class Professionals(db.Model):
    __tablename__ = "service_professional_details"
    professional_id = db.Column(db.Integer, autoincrement = True, primary_key = True)
    user_name = db.Column(db.String, unique = True, nullable = False)
    company_name = db.Column(db.String, nullable = False)
    contact_no=db.Column(db.Integer, nullable=False)
    service_id=db.Column(db.Integer, db.ForeignKey('service_details.service_id'), nullable=False)
    service_type = db.Column(db.String, nullable = False)
    rating = db.Column(db.Integer, default = 0)
    flagged = db.Column(db.Boolean, default = False, autoincrement=True)
    pincode = db.Column(db.Integer, nullable = False)
    experience = db.Column(db.Integer, nullable = False, default = 0)
    profile_doc = db.Column(db.String,nullable = False, default="None")
    status=db.Column(db.String, default='Pending')



class Services(db.Model):
    __tablename__ = "service_details"
    service_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    service_name = db.Column(db.String, nullable = False)
    service_description = db.Column(db.String, nullable = True)
    service_type = db.Column(db.String, nullable = False)
    charges = db.Column(db.Integer, nullable = False)
    time_required=db.Column(db.Integer,nullable=False)
    professionals=db.relationship('Professionals', backref='services', lazy=True)


class Service_Requests(db.Model):
    __tablename__ = "service_request_details"
    request_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    service_id = db.Column(db.Integer, db.ForeignKey("service_details.service_id"), nullable = False)
    customer_name = db.Column(db.Integer, db.ForeignKey("customer_details.full_name"), nullable = False)
    professional_name=db.Column(db.Integer,db.ForeignKey('service_professional_details.company_name'),nullable=False)
    requirements = db.Column(db.String, nullable = True)
    budget = db.Column(db.Integer, nullable = True)
    type = db.Column(db.String, nullable = False)
    request_date=db.Column(db.DateTime, nullable=False)
    completion_date=db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String, default = "Pending")
    rating=db.Column(db.Integer, nullable=True)
    remarks=db.Column(db.String, nullable=True)
    