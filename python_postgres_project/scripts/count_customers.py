from database.connection import get_connection

def count_customer():
    conn=None
    try:
        conn=get_connection()
        cursor = conn.cursor()
        query ="""
        SELECT count(*) FROM public.customers;
        """
        cursor.execute(query)
        total_customers =cursor.fetchone()[0]
        print(f"Total Customers: {total_customers}")
        conn.close()
    except Exception as e:
        print("Error as ",e)
    finally:
        if conn:
            conn.close()

if __name__=="__main__":
    count_customer()