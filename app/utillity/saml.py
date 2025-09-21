from functools import wraps
from flask import request, session, redirect
from onelogin.saml2.auth import OneLogin_Saml2_Auth



def saml_auth_required(f):
    """
    Decorator to initialize SAML auth and inject it into the route function.
    The decorated route must accept 'saml_auth' as a keyword argument.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Convert Flask request to OneLogin SAML format
        url_data = {
            'https': 'on' if request.scheme == 'https' else 'off',
            'http_host': request.host,
            'script_name': request.path,
            'server_port': request.environ.get('SERVER_PORT'),
            'get_data': request.args.copy(),
            'post_data': request.form.copy()
        }
        saml_auth = OneLogin_Saml2_Auth(url_data, custom_base_path='saml')
        kwargs['saml_auth'] = saml_auth
        return f(*args, **kwargs)
    
    return decorated_function


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'saml_user' not in session:
            return redirect('/auth/saml/login')
        return f(*args, **kwargs)
    return decorated