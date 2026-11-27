import sqlite3
from typing import Any
from schema.models import ProductCreate

class Database:

  #Initialize the database connection
  def __init__(self):
    self.conn = sqlite3.connect("product.db",check_same_thread=False)
    self.cursor = self.conn.cursor()
    self.create_table()

  def create_table(self):
    self.cursor.execute('''
      CREATE TABLE IF NOT EXISTS products(
        id INTEGER primary key,
        name TEXT not null,
        price REAL not null,
        stock INTEGER not null,
        )
    ''')
    # self.conn.commit()

  def create(self,product: ProductCreate):
    self.cursor.execute('SELECT MAX(id) FROM products')
    new_id = self.cursor.fetchone()[0]
    if new_id is None:
      product.id = 1001
    else:
      product.id = new_id + 1

    self.cursor.execute('''
      INSERT INTO products(id, name, price, stock)
      VALUES(:id, :name, :price, :stock)
    ''',{
        "id":new_id,
         **product.model_dump()
    })
    self.conn.commit()
    return new_id

  def get(self,id:int) -> dict[str, Any]:
    self.cursor.execute('SELECT * FROM products WHERE id = :id',{"id":id})
    result = self.cursor.fetchone()
    return {
      "id": result[0],
      "name": result[1],
      "price": result[2],
      "stock": result[3]
    } if result else None

  def update(self,id:int,product_update: ProductCreate):
    self.cursor.execute('''
      UPDATE products SET name = :name, price = :price, stock = :stock WHERE id = :id
    ''',{
        "id":id,
         **product_update.model_dump()
    })
    self.conn.commit()
