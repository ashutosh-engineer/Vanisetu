from flask import Flask, request
from config.config import DevelopementConfig,TestingConfig,ProductionConfig

app=Flask(__name__)


@app.route("/")
def server_status():
    return "Server is Running (Welcome to Vanisetu)", 200

# Factory app for production and testing, Developement
def create_app(config_class = DevelopementConfig):
    from database.init_db import create_data_models
    from routes.translator import translate
    app=Flask(__name__)

    # Calling the method to initilize create /check Db existence
    create_data_models()
    # ------------------------------------------------------
    app.register_blueprint(translate, url_prefix="/tranlsate/v1")
    

    return app

# def create_app(config_class= ProductionConfig):
#     pass

# def create_app(config_class = TestingConfig):
#     pass

if __name__=="__main__" :
    app = create_app()
    app.run(debug=True);
