from database.connection import get_connection


def insert_customer(customers):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
        insert into public.customers(customer_name, city, email)
        values(%s,%s,%s) returning customer_id"""
        cursor.executemany(query, (customers))
        conn.commit()
        print(f"Customer inserted successfully")
        cursor.close()

    except Exception as e:
        if conn:
            conn.rollback()

        print(f"Insertion Failed :{e}")
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    customers=[
        ("Vignesh", "Hyderabad", "suresh@gmail.com"),
        ("Ramesh", "Hyderabad", "ramesh@gmail.com"),
        ("Mahesh", "Bangalore", "mahesh@gmail.com"),
        ("Rajesh", "Chennai", "rajesh@gmail.com"),
        ("Kiran", "Vijayawada", "kiran@gmail.com"),
        ("Arun", "Mumbai", "arun@gmail.com"),
        ("Vijay", "Delhi", "vijay@gmail.com"),
        ("Kumar", "Pune", "kumar@gmail.com"),
        ("Praveen", "Hyderabad", "praveen@gmail.com"),
        ("Naveen", "Goa", "naveen@gmail.com")
    ]
insert_customer(customers)