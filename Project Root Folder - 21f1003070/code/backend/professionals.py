from flask import render_template, request, redirect, url_for, flash
from flask import current_app as app 
import matplotlib.pyplot as plt
from .models import *
from werkzeug.utils import secure_filename



@app.route("/dashboard/professional/<int:professional_id>/")
def professional_dashboard(professional_id):
    professional=Professionals.query.filter_by(professional_id=professional_id).first()
    service_requests = Service_Requests.query.filter_by(professional_name = professional.company_name).all()
    services = Services.query.all()
    customers = Customers.query.all()
    return render_template("service_professional_dashboard.html", professional = professional, service_requests = service_requests, customers = customers, services = services)



@app.route('/professional/<int:request_id>/edit_service_request', methods=['POST','GET'])
def edit_service_request(request_id):
    if request.method=='POST':
        service_request=Service_Requests.query.filter_by(request_id=request_id).first()  
        professional=Professionals.query.filter_by(company_name=service_request.professional_name).first()  
        if not service_request:
            flash('Service Request does not exist')
            return redirect(url_for('professional_dashboard'))
        status=request.form.get('status')
        service_request.status=status
        db.session.commit()
        flash('Request Status Updated Successfully')
        return redirect(url_for('professional_dashboard',professional_id=professional.professional_id))
    service_request=Service_Requests.query.filter_by(request_id=request_id).first()
    professional=Professionals.query.filter_by(company_name=service_request.professional_name).first()
    return render_template('edit_req_status.html', service_request=Service_Requests.query.filter_by(request_id=request_id).first(),professional=professional)

