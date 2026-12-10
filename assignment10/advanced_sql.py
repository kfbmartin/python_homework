import sqlite3

try: 
    # Connect to the SQLite database
    with sqlite3.connect("../db/lesson.db") as conn:
        conn.execute("PRAGMA foreign_keys = 1")
        cursor = conn.cursor()

        # Task 1: Complex JOINs with Aggregation

        cursor.execute("""
            SELECT orders.order_id,
                ROUND(SUM(products.price * line_items.quantity), 2) AS total_price
            FROM orders
            JOIN line_items
            ON orders.order_id = line_items.order_id
            JOIN products
            ON line_items.product_id = products.product_id
            GROUP BY orders.order_id
            ORDER BY orders.order_id
            LIMIT 5;
        """)

        orders = cursor.fetchall()

        print("Task 1: Complex JOINs with Aggregation")

        for order in orders: 
            print(order)

        # Task 2: Understanding Subqueries    
        cursor.execute("""
            SELECT customers.customer_name,
                ROUND(AVG(total_price), 2) AS average_total_price
            FROM customers
            LEFT JOIN (
                SELECT orders.customer_id AS customer_id_b,
                    SUM(products.price * line_items.quantity) AS total_price
                FROM orders
                JOIN line_items
                ON orders.order_id = line_items.order_id
                JOIN products
                ON line_items.product_id = products.product_id
                GROUP BY orders.order_id
            ) AS order_totals
            ON customers.customer_id = order_totals.customer_id_b
            GROUP BY customers.customer_id;
        """)

        customers = cursor.fetchall()

        print("Task 2: Understanding Subqueries")

        for customer in customers: 
            print(customer)  

        # Task 3: An Insert Transaction Based on Data  
        cursor.execute("""
            SELECT customer_id 
            FROM customers
            WHERE customer_name = 'Perez and Sons';
        """)

        customer_id = cursor.fetchone()[0]
        print(customer_id)

        cursor.execute("""
            SELECT employee_ID
            FROM employees
            WHERE first_name = 'Miranda'
            AND last_name = 'Harris';
        """)

        employee_id = cursor.fetchone()[0]
        print(employee_id)

        cursor.execute("""
            SELECT product_id, product_name, price
            FROM products 
            ORDER BY price
            LIMIT 5;
        """)

        products = cursor.fetchall()
        print(products)

        cursor.execute("""
            INSERT INTO orders (customer_id, employee_id, date) 
            VALUES (?, ?, DATE('now'))
            RETURNING order_id;
            """, (customer_id, employee_id))

        order_id = cursor.fetchone()[0]
        print(order_id)

        quantity = 10 
        for product in products:
            product_id = product[0]

            cursor.execute("""
            INSERT INTO line_items (order_id, product_id, quantity)
            VALUES (?,?,?);

            """, (order_id, product_id, quantity))

        cursor.execute("""
            SELECT line_item_id, quantity, product_name
            FROM line_items 
            JOIN products
            ON line_items.product_id = products.product_id
            WHERE order_id = ?;
        """, (order_id,))

        line_items = cursor.fetchall()

        print("Task 3: An Insert Transaction Based on Data")

        for line_item in line_items:
            print(line_item)

        # Task 4: Aggregation with HAVING
        cursor.execute("""
            SELECT employees.employee_id, first_name, last_name, COUNT(orders.order_id) AS employee_orders
            FROM employees
            JOIN orders
            ON employees.employee_id = orders.employee_id
            GROUP BY employees.employee_ID
            HAVING employee_orders  > 5;
        """)

        employees = cursor.fetchall()

        print("# Task 4: Aggregation with HAVING")

        for employee in employees:
            print(employee)

except sqlite3.Error as e:
    print(f"Database error: {e}")

finally: 
    if 'conn' in locals():
        conn.close()