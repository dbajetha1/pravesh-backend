
from app import create_app
from app.services.logger_client import LoggerClient

logger = LoggerClient(__name__).get_logger()
app = create_app()

if __name__ == "__main__":
    logger.info("Starting Flask app...")
    app.run(debug=True)

# from functools import wraps
# def t1(f):
#     @wraps(f)
#     def decorated_function(*args, **kwargs):
#         print("Hello, World!")
#         kwargs["dfs"]= "dffers"
#         kwargs["dafs"]= "dffers"
#         return f(*args, **kwargs)
#     return decorated_function

# @t1
# def test(dfs):
#     print(dfs)
#     print("Test function")

# test()