from flask import render_template, request, redirect, url_for,flash
from flask import current_app as app 
import matplotlib.pyplot as plt
from datetime import datetime
from .models import *
from werkzeug.utils import secure_filename


@app.route("/dashboard/customer/<int:customer_id>/")
def customer_dashboard(customer_id):
    customer = Customers.query.filter_by(customer_id = customer_id).first()
    professionals=Professionals.query.filter_by(status='Approved',flagged=False, pincode=customer.pincode).all()
    service_requests = Service_Requests.query.filter_by(customer_name=customer.full_name).all()
    services=Services.query.all()
    return render_template("customer_dashboard.html", customer = customer, professionals = professionals, services=services, service_requests = service_requests)



@app.route('/search/customer/<int:customer_id>')
def customer_search(customer_id):
    query = request.args.get("word")
    customer = Customers.query.filter_by(customer_id = customer_id).first()
    professionals = Professionals.query.filter_by(status='Approved',flagged=False,pincode = customer.pincode).all()
    if query:
        results = Services.query.filter(Services.service_type.ilike(f"%{query}%")).all()
    else:
        results = Services.query.limit(20).all()
    return render_template("customer_search.html",customer=customer,results=results,professionals=professionals)



@app.route('/services/<int:customer_id>/<int:service_id>', methods=['POST'])
def services(customer_id,service_id):
    customer=Customers.query.filter_by(customer_id=customer_id).first()
    pincode=customer.pincode
    services=Services.query.filter_by(service_id=service_id).all()
    return render_template('services.html',customer=customer, services=services, professionals=Professionals.query.filter_by(status='Approved', flagged = False, pincode=pincode, service_id=service_id).all())


@app.route('/services/<int:customer_id>/<int:service_id>/book_service/<int:professional_id>', methods=['POST','GET'])
def book_service(customer_id,service_id, professional_id):
    if request.method=='POST':
        customer=Customers.query.filter_by(customer_id=customer_id).first()
        customer_name=customer.full_name
        professional=Professionals.query.filter_by(professional_id=professional_id).first()
        service=Services.query.filter_by(service_id=service_id).first()
        date=datetime.today()
        requirement=request.form.get('requirement')
        service_request=Service_Requests(customer_name=customer_name, professional_name=professional.company_name, service_id=service.service_id,requirements=requirement,budget="500",request_date=datetime.today(),status='Requested',type=service.service_type)
        db.session.add(service_request)
        db.session.commit()
        return redirect(url_for('customer_dashboard',customer_id=customer.customer_id,msg="Booking done successfully",date=date))
    return render_template('book_service.html',customer=Customers.query.filter_by(customer_id=customer_id).first(), service=Services.query.get(service_id), professional=Professionals.query.filter_by(professional_id=professional_id).first(),date=datetime.today())


@app.route('/services/customer/<int:request_id>/edit',  methods=["POST","GET"])   #route for editing existing service by Admin
def edit_service_by_customer(request_id):
    if request.method=="POST":
        service_request=Service_Requests.query.filter_by(request_id=request_id).first()
        if not service_request:
            flash('Service Does Not Exist')
            return redirect(url_for('customer_dashboard'))
        customer=Customers.query.filter_by(full_name=service_request.customer_name).first()
        requirement=request.form.get('requirement')
        service_request.requirements=requirement
        db.session.commit()
        return redirect(url_for('customer_dashboard',customer_id=customer.customer_id))
    service_request=Service_Requests.query.filter_by(request_id=request_id).first()
    return render_template('edit_request_customer.html', service_request=service_request,customer=Customers.query.filter_by(full_name=service_request.customer_name).first())


@app.route('/services/customer/<int:request_id>/delete',  methods=["POST","GET"])   #route for editing existing service by Admin
def delete_service_by_customer(request_id):
    service_request=Service_Requests.query.filter_by(request_id=request_id).first()
    if not service_request:
        return redirect(url_for('customer_dashboard'))
    customer=Customers.query.filter_by(full_name=service_request.customer_name).first()
    db.session.delete(service_request)
    db.session.commit()
    flash('Service Request Deleted successfully')
    return redirect(url_for('customer_dashboard',customer_id=customer.customer_id))


@app.route('/services/<int:request_id>/close_service', methods=['POST','GET'])
def close_service(request_id):
    if request.method=="POST":
        service_request=Service_Requests.query.filter_by(request_id=request_id).first()
        customer=Customers.query.filter_by(full_name=service_request.customer_name).first()
        customer_id=customer.customer_id
        rating=request.form.get('rating')
        remarks=request.form.get('remarks')
        service_request.rating=rating
        service_request.remarks=remarks
        service_request.completion_date=datetime.today()
        service_request.status='Closed'
        db.session.commit()
        return redirect(url_for('customer_dashboard',customer_id=customer_id))
    service_request=Service_Requests.query.filter_by(request_id=request_id).first()
    return render_template('close_service.html',service_request=service_request,customer=Customers.query.filter_by(full_name=service_request.customer_name).first())

