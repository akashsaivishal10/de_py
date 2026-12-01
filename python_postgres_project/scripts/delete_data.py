from database.connection import get_connection

def delete_customer(customer_id):
    conn=None
    try:
        conn=get_connection()
        cursor = conn.cursor()
        query ="""
        delete from public.customers
        where customer_id =%s
        returning customer_id;"""
        cursor.execute(query,(customer_id,))
        deleted = cursor.fetchone()
        if deleted:
            conn.commit()
            print("Customer deleted:", deleted[0])
        else :
            conn.rollback()
            print("Customer not found")

    
    except Exception as e:
        if conn:
            conn.rollback()
        print("Delete failed:", e)
    finally:
        if conn:
            conn.close()
        
if __name__ == "__main__":
    delete_customer(3)      