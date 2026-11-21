# from database import get_connection

# conn = get_connection()
# print("Database connected!")
# conn.close()

from database import create_tables

create_tables()
print("Tables created!")