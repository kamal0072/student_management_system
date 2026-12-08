from database import get_connection

conn = get_connection()

if conn:
    print("Database connected successfully...")
else:
    print("somethig went wrong.....")
