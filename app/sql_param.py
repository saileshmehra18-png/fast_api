from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "product.db"
conn = sqlite3.connect(DB_PATH)

cursor  = conn.cursor()

#create a table
cursor.execute('''
  CREATE TABLE IF NOT EXISTS products(
    id INTEGER primary key,
    name TEXT not null,
    price REAL not null,
    stock INTEGER not null,
    status TEXT not null
    )
''')

#Insert row in database
# cursor.execute('''
#   INSERT INTO products(id, name, price, stock, status)
#   VALUES(1002, 'Product 2', 13.87, 50, 'active')
# ''')

# selecting data from database
# cursor.execute('SELECT name,price FROM products WHERE id = 1001')

# all_rows = cursor.fetchall()
# print(all_rows)

stock = int(input("Enter the stock: "))
id = int(input("Enter the id: "))
cursor.execute('''
  UPDATE products SET stock = :stock WHERE id = :id
''',{"stock":stock,"id":id})

# cursor.execute('''
#   UPDATE products SET price = 15.99 WHERE id = 1001
# ''')

# cursor.execute('''
#   DELETE FROM products WHERE id = 1002
# ''')

# cursor.execute('DROP TABLE products')
conn.commit()
conn.close()
