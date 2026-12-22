import os

from flask import Flask
from templates.auth import auth_bp, init_auth, login_required
from templates.home import home_bp
from templates.home_admin import home_admin_bp
from templates.salidas import iniciar_monitor_notificaciones, salidas_bp

app = Flask(__name__)
app.secret_key = "contraseña"
init_auth(app)
app.register_blueprint(auth_bp)
app.register_blueprint(home_bp)
app.register_blueprint(home_admin_bp)
app.register_blueprint(salidas_bp)

if os.environ.get("WERKZEUG_RUN_MAIN") == "true" or not app.debug:
    iniciar_monitor_notificaciones(app)

if __name__ == '__main__':
    app.run(debug=True, port=5005)

    #"r@m0$.26"

#APLICACION PRINCIPAL EN DONDE SE INICIAN LOS "BLUEPRINTS"
#SIRVEN PARA MANDAR A LLAMAR LAS FUNCIONES DE CADA APLICACION
#AL IGUAL QUE PARA INICIAR LAS NOTIFICACIONES A USUARIOS
