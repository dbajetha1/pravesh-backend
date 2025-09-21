from flask import Blueprint, redirect, session
from app.utillity.saml import login_required, saml_auth_required # import the decorator
from app.services.logger_client import LoggerClient

logger = LoggerClient(__name__).get_logger()

auth_bp = Blueprint("auth", __name__)

@auth_bp.route('/saml/login')
@login_required
def saml_login(saml_auth):
    """Redirect to IdP for login"""
    logger.info("Initiating SAML login")
    return redirect(saml_auth.login())

@auth_bp.route('/saml/acs', methods=['POST'])
@saml_auth_required
def saml_acs(saml_auth):
    """ACS endpoint: IdP posts SAML Response here"""
    logger.info("Processing SAML response")
    saml_auth.process_response()
    errors = saml_auth.get_errors()
    if errors:
        return f"SAML validation failed: {errors}", 400
    if not saml_auth.is_authenticated():
        return "User not authenticated via SAML", 401

    # Store user info in session
    session['saml_user'] = {
        'name_id': saml_auth.get_nameid(),
        'attributes': saml_auth.get_attributes()
    }

    return "SAML authentication successful!"

@auth_bp.route('/saml/logout')
@login_required
def saml_logout(saml_auth):
    logger.info("Initiating SAML logout")
    session.pop('saml_user', None)
    """Optional: trigger SAML logout"""
    return redirect(saml_auth.logout())