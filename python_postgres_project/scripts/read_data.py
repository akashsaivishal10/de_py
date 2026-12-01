from database.connection import get_connection

def read_customer():
    conn =None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query ="""
        select
	        customer_id,
	        customer_name,
	        city,
	        email,
	        created_at
        from
	    public.customers
        order by customer_id;
        """
        cursor.execute(query)
        records = cursor.fetchall()
        for row in records :
            print(row)
        cursor.close()
    except Exception as e:
        print(f"Error reading data: {e}")  
    
    finally :
        if conn:
            conn.close()
if __name__ =="__main__" :
    read_customer()       
        