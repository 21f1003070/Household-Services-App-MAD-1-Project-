from flask import render_template, request, redirect, url_for, flash
from flask import current_app as app 
import matplotlib.pyplot as plt
import numpy as np
from .models import *


@app.route("/dashboard/admin")
def admin_dashboard():
    admin=Login.query.filter_by(role="Admin").first()
    services = Services.query.all()
    professionals = Professionals.query.all()
    requests = Service_Requests.query.all()
    customers = Customers.query.all()

    return render_template("admin_db.html",user_name=admin.user_name, professionals = professionals, customers = customers, services = services, service_requests = requests)



@app.route("/flag/admin/<string:user_name>/") 
def flag_user_admin_page(user_name):

    user = Login.query.filter_by(user_name = user_name).first()
    if user.role == "Customer":
        usr = Customers.query.filter_by(user_name = user_name).first()
    elif user.role == "Professional":
        usr = Professionals.query.filter_by(user_name = user_name).first()

    usr.flagged = True
    db.session.commit()
    return redirect(url_for("admin_search", user_name = user_name))


@app.route("/unflag/admin/<string:user_name>/") 
def unflag_user_admin_page(user_name):

    user = Login.query.filter_by(user_name = user_name).first()
    if user.role == "Customer":
        usr = Customers.query.filter_by(user_name = user_name).first()
    elif user.role == "Professional":
        usr = Professionals.query.filter_by(user_name = user_name).first()

    usr.flagged = False
    db.session.commit()
    return redirect(url_for("admin_dashboard", user_name = user_name))



@app.route("/search/admin",methods=["POST","GET"])
def admin_search():
    admin=Login.query.filter_by(role="Admin").first()
    user=Login.query.all()
    query = request.args.get("word")
    if query:
        results1 = Professionals.query.filter(Professionals.service_type.ilike(f"%{query}%") | Professionals.company_name.ilike(f"%{query}%") | Professionals.pincode.ilike(f"%{query}%")) .all()
        results2=Customers.query.filter(Customers.pincode.ilike(f"%{query}%")) .all()
    else:
        results1 = Professionals.query.all() 
        results2= Customers.query.all()
    return render_template("admin_search.html",user_name=admin.user_name, results1=results1,results2=results2,user=user)


@app.route('/services/add_service/', methods=["POST","GET"])  #URL for adding new service by Admin
def add_service():
    if request.method=="POST":
        service_name=request.form.get('name')
        type=request.form.get('service_type')
        description=request.form.get('desc')
        budget=request.form.get('budget')
        time=request.form.get('time')
        if service_name == '' or type == '' or description == '' or budget == '' or time == '':
            flash('Please enter all the fields.')
            return redirect(url_for('add_service'))
        service=Services(service_name=service_name,service_type=type,service_description=description,charges=budget,time_required=time)
        db.session.add(service)
        db.session.commit()
        return redirect(url_for('admin_dashboard'))
    return render_template('add_service.html')


@app.route('/services/<int:service_id>/edit',  methods=["POST","GET"])   #URL for editing existing service by Admin
def edit_service(service_id):
    if request.method=="POST":
        service=Services.query.filter_by(service_id=service_id).first()
        if not service:
            flash('Service Does Not Exist')
            return redirect(url_for('admin_dashboard'))
        type=request.form.get('service_type')
        description=request.form.get('description')
        budget=request.form.get('budget')
        time=request.form.get('time')
        if type == '' or description == '' or budget == '' or time == '':
            flash('fields cannot be empty.')
            return redirect(url_for('edit_service',service_id=service.service_id,msg="Please enter all the fields"))
        service.charges=budget
        service.service_description=description
        service.time_required=time
        db.session.commit()
        return redirect(url_for('admin_dashboard'))
    return render_template('edit_service.html', service=Services.query.get(service_id))



@app.route('/services/<int:service_id>/delete', methods=["POST","GET"])    #URL for deleting existing service by Admin
def delete_service(service_id):
    service=Services.query.filter_by(service_id=service_id).first()
    if not service:
        flash('Service Does Not Exist')
        return redirect(url_for('admin_dashboard'))
    db.session.delete(service)
    db.session.commit()
    return redirect(url_for('admin_dashboard'))



@app.route('/professionals/<int:professional_id>/update_status', methods=["POST","GET"])
def update_professional(professional_id):
    if request.method=="POST":
        professional=Professionals.query.filter_by(professional_id=professional_id).first()
        admin=Login.query.filter_by(role="Admin").first()
        if not professional:
            flash('Professional does not exist')
            return redirect(url_for('admin_dashboard'),admin=admin)
        status=request.form.get('status')
        professional.status=status
        db.session.commit()
        return redirect(url_for('admin_dashboard'))
    return render_template('update_status.html', professional=Professionals.query.filter_by(professional_id=professional_id).first(),admin=Login.query.filter_by(role="Admin").first())


@app.route("/admin_summary")
def admin_summary():
    plot=get_professionals_summary()
    admin=Login.query.filter_by(role="Admin").first()
    plot.savefig("./Static/professionals_summary.jpeg")
    plot.clf()
    return render_template("admin_summary.html",user_name=admin.user_name)

def get_professionals_summary():
    requests1=Service_Requests.query.filter_by(status="Accepted").all()
    requests2=Service_Requests.query.filter_by(status="Pending").all()
    requests3=Service_Requests.query.filter_by(status="Closed").all()
    requests4=Service_Requests.query.filter_by(status="Declined").all()
    labels = "Accepted", "Pending" , "Closed", "Declined"
    sizes = [len(requests1), len(requests2),len(requests3),len(requests4)]
    colors=["yellow", "xkcd:blue"]
    fig, ax = plt.subplots()
    ax.pie(sizes, labels = labels, autopct = '%1.1f%%', colors = colors)
    return fig
