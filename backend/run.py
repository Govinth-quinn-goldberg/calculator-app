# from app import create_app
# def run():
#     app=create_app()
#     app.run(debug=True)
# run()

from app import create_app
from app.extenstion import db

app=create_app()

with app.app_context():
    try:
        db.engine.connect()
        print("db connected succ")
    except Exception as e:
        print("db connection failed ", e)
if __name__ == "__main__":
    app.run(debug=True)
    
# from app.config import Config

# url = Config.SQLALCHEMY_DATABASE_URI

# print("URL exists:", url is not None)
# print("URL length:", len(url) if url else 0)
# print("Has PostgreSQL scheme:", url.startswith("postgresql+") if url else False)
# print("Ends with database name:", url.endswith("/calcvault_db") if url else False)