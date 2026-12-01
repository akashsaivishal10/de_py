from database.connection import get_connection


def fetch_data(city):

    conn = None

    try:
        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT *
            FROM public.customers
            WHERE city = %s
            ORDER BY customer_id;
        """

        cursor.execute(query, (city,))

        records = cursor.fetchall()

        for row in records:
            print(row)

        cursor.close()

    except Exception as e:
        print(f"Error while fetching data: {e}")

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    fetch_data("Hyderabad")
