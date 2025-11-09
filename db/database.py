import aiosqlite
import asyncio

async def create_table():
    db = await aiosqlite.connect('database.db')
    await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            balance REAL DEFAULT 0
        )
        """)
    await db.commit()
    await db.close()
    
# CRUD CREATE READ UPDATE DELETE
async def create_user(name: str):
    async with aiosqlite.connect('database.db') as db:
        cur = await db.execute("INSERT INTO users (name) VALUES (?)", (name,))
        await db.commit()
        return cur.lastrowid

async def get_user(id:int):
    async with aiosqlite.connect('database.db') as db:
        cur = await db.execute("SELECT * FROM users WHERE id = ?", (id,))
        user = await cur.fetchone()
        return user
    
async def get_all_users():
    pass

async def update_user(id:int, name:str = None, balance:float = None):
    async with aiosqlite.connect('database.db') as db:
        await db.execute("UPDATE users SET name = ? WHERE id = ?", (name, id))
        await db.commit()
        return await get_user(id)
        
async def delete_user(id:int):
    async with aiosqlite.connect('database.db') as db:
        await db.execute("DELETE FROM users WHERE id = ?", (id,))
        await db.commit()
        return True

asyncio.run(create_table())
# print(asyncio.run(create_user('Леха')))
# print(asyncio.run(get_user(1)))
# print(asyncio.run(update_user(1, name='Игорь')))
print(asyncio.run(delete_user(1)))