from flask import Flask
from backend.models import *

my_app = None  # initial value

def init_app():
    my_app = Flask(__name__)    # object of Flask
    my_app.debug = True
    my_app.secret_key = "super secret key"
    
    my_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///21f1003070_household_services_app_database.sqlite3"
    my_app.app_context().push() # direct access of app by other modules (database, authentication)
    db.init_app(my_app)   # object.method(<parameter>)
    #api.init_app(my_app)
    print("Household Services Application started...")
    return my_app

app = init_app()
from backend.controllers import *

if __name__ == "__main__":
    app.run()
