from fastapi import FastAPI
import mysql.connector

app = FastAPI()

# MySQL connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="sampledb"
    )

# POST
@app.post("/items")
def create_item(name: str, price: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO items (name, price) VALUES (%s, %s)",
        (name, price)
    )
    conn.commit()
    conn.close()
    return {"message": "Item created"}

# GET all
@app.get("/items")
def get_items():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    conn.close()
    return items

# GET by id
@app.get("/items/{item_id}")
def get_item(item_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items WHERE id=%s", (item_id,))
    item = cursor.fetchone()
    conn.close()
    return item

# PUT
@app.put("/items/{item_id}")
def update_item(item_id: int, name: str, price: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE items SET name=%s, price=%s WHERE id=%s",
        (name, price, item_id)
    )
    conn.commit()
    conn.close()
    return {"message": "Item updated"}

# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM items WHERE id=%s", (item_id,))
    conn.commit()
    conn.close()
    return {"message": "Item deleted"}