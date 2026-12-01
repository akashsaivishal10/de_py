from database.connection import get_connection

def update_customer(customer_id,city):
    conn=None
    try:
        conn=get_connection()
        cursor = conn.cursor()
        query="""
        update public.customers
        set city=%s
        where customer_id=%s
        returning customer_id;
        """
        cursor.execute(query,(city,customer_id))
        updated =  cursor.fetchone()
        if updated:
            conn.commit()
            print("customer updated sucessfully")
        else:
            conn.rollback()
            print("customer not found")
        cursor.close()
    except Exception as e:
        if conn:
            conn.rollback()
        print("updated failed ",e)
    
    finally:
        if conn:
            conn.close()

if __name__ =="__main__":

    update_customer(4,"Hyderabad")