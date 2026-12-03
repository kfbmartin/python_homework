import sqlite3

def add_publisher(cursor, publisher_id, name):
    try:
        cursor.execute("INSERT INTO publishers (publisher_id, name) VALUES (?, ?)", (publisher_id, name))

    
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_magazine(cursor, name, magazine_id, publisher_id):
    try:
        cursor.execute("INSERT INTO magazines (name, magazine_id, publisher_id) VALUES (?,?,?)", (name, magazine_id, publisher_id))
    except sqlite3.IntegrityError as e:
        print(f"Unable to add {name}: {e} .")

def add_subscriber(cursor, subscriber_id, name, address):
    try:

        cursor.execute("""
            SELECT subscriber_id 
            FROM subscribers
            WHERE name = ? AND address =?
            """, (name, address))

        existing_subscriber = cursor.fetchone()

        if existing_subscriber is None:
            cursor.execute("INSERT INTO subscribers(subscriber_id, name, address) VALUES (?,?,?)", (subscriber_id, name, address))

        else:
            print(f"{name} is already in the database")
    except sqlite3.IntegrityError as e: 

        print(f"Unable to add subscriber {e}.")

def add_subscription(cursor, subscription_id, magazine_id, subscriber_id, expiration_date):
    try:
        cursor.execute("""
            SELECT subscription_id
            FROM subscriptions
            WHERE magazine_id = ? AND subscriber_id = ? AND expiration_date =?
             """, (magazine_id, subscriber_id, expiration_date))

        existing_subscription = cursor.fetchone()

        if existing_subscription is None:
            cursor.execute("INSERT INTO subscriptions (subscription_id, magazine_id, subscriber_id, expiration_date) VALUES (?,?,?,?)", (subscription_id, magazine_id, subscriber_id, expiration_date))

        else:
            print(f"Subscription {subscription_id} is already in the database.")
    
    except sqlite3.IntegrityError as e:

        print(f"Unable to add subscription: {e}.")

# Task 1: Create a New SQLite Database

try: 
# Connect to a new SQLite database
    with  sqlite3.connect("../db/magazines.db") as conn:  # Create the file here, so that it is not pushed to GitHub!
        conn.execute("PRAGMA foreign_keys = 1")
        cursor = conn.cursor()
        print("Database created and connected successfully.")

        # Task 2: Define Database Structure

        # Create publishers table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
        """)
        # Create magazines table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            name TEXT NOT NULL UNIQUE,
            magazine_id INTEGER PRIMARY KEY,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id)
        )
        """)
        # Create subscribers table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
        """)
        # Create subscriptions table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            magazine_id INTEGER NOT NULL,
            subscriber_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id),
            FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id)
        )
        """)

        print("Tables created successfully.")

        # Insert Publishers Data

        add_publisher(cursor, 1 , "Hearst")
        add_publisher(cursor, 2, "Conde Nast")
        add_publisher(cursor, 3, "Meredith")

        # Insert Magazines
        add_magazine(cursor, "Cosmopolitan", 1, 1)
        add_magazine(cursor, "Vogue", 2, 2)
        add_magazine(cursor, "People", 3, 3)

        # Insert Subscribers
        add_subscriber(cursor, 1, "Jane Smith", "101 Main Street")
        add_subscriber(cursor, 2, "John Smith", "100 P Street" )
        add_subscriber(cursor, 3, "Clark Kent", "100 A Street" )

        # Insert Subscriptions
        add_subscription(cursor, 1, 1, 1, "2027-12-31")
        add_subscription(cursor, 2, 2, 2, "2027-06-30")
        add_subscription(cursor, 3, 3, 3, "2027-09-30")

        conn.commit() 

        print("Data inserted successfully.")

        # Verify record counts
        for table in ["publishers", "magazines", "subscribers", "subscriptions"]:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            print(f"{table}: {cursor.fetchone()[0]}")

# Task 4: Write SQL Queries
        cursor.execute("""
            SELECT * 
            FROM subscribers""")

        subscribers = cursor.fetchall()

        for subscriber in subscribers:
            print(subscriber)

        cursor.execute("""
            SELECT * 
            FROM magazines
            ORDER BY name
            """)

        magazines = cursor.fetchall()

        for magazine in magazines:
            print(magazine)

        cursor.execute("""
            SELECT m.name, p.name
            FROM magazines AS m
            JOIN publishers AS p
            ON p.publisher_id = m.publisher_id
            WHERE p.name = 'Hearst'
            
            """)

        magazines = cursor.fetchall()

        for magazine in magazines:
            print(magazine)


    # The "with" statement commits successful transactions and rolls back transactions which cause exceptions within the block.  You must close the connection explicitly with conn.close().
    conn.close()

except sqlite3.Error as e:

    print(f"Database error: {e}")



