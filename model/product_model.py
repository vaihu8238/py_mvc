from database.db_connection import get_connection

class ProductModel:

    def add_product(self, name, price, quantity):
        conn = get_connection()
        cursor = conn.cursor()

        query = "INSERT INTO products(name,price,quantity) VALUES(%s,%s,%s)"
        cursor.execute(query,(name,price,quantity))

        conn.commit()
        conn.close()


    def get_products(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM products")
        data = cursor.fetchall()

        conn.close()
        return data


    def delete_product(self, pid):
        conn = get_connection()
        cursor = conn.cursor()

        query="DELETE FROM products WHERE id=%s"
        cursor.execute(query,(pid,))

        conn.commit()
        conn.close()