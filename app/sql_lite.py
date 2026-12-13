from contextlib import contextmanager
from pathlib import Path
import sqlite3
from typing import Any
from app.schema.product import ProductCreate

DB_PATH = Path(__file__).resolve().parent / "product.db"

class Database:

  #Initialize the database connection
  def connect_to_db(self):
    self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    self.cursor = self.conn.cursor()

  def create_table(self):
    self.cursor.execute('''
      CREATE TABLE IF NOT EXISTS products(
        id INTEGER primary key,
        name TEXT not null,
        price REAL not null,
        stock INTEGER not null
        )
    ''')
    # self.conn.commit()

  def create(self,product: ProductCreate):
    self.cursor.execute('SELECT MAX(id) FROM products')
    new_id = self.cursor.fetchone()[0]
    if new_id is None:
      product_id = 1001
    else:
      product_id = new_id + 1

    self.cursor.execute('''
      INSERT INTO products(id, name, price, stock)
      VALUES(:id, :name, :price, :stock)
    ''',{
        "id":product_id,
         **product.model_dump()
    })
    self.conn.commit()
    return product_id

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

    data = product_update.model_dump(exclude_none=True)
    set_clause = ','.join(f"{key}=:{key}" for key in data)
    self.cursor.execute('''
      UPDATE products SET '''+ set_clause +''' WHERE id = :id
    ''',{
        "id":id,
         **data
    })
    self.conn.commit()

    return self.get(id)

  def delete(self,id:int):
    self.cursor.execute('DELETE FROM products WHERE id = :id',{"id":id})
    self.conn.commit()

  def close(self):
    self.conn.close()


@contextmanager
def managed_db():
  db = Database()
  db.connect_to_db()
  db.create_table()
  try:
    yield db
  finally:
    db.close()

if __name__ == "__main__":
  with managed_db() as db:
    print(db.get(1001))
