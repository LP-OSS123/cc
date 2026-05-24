"""SQLite 数据库初始化与连接管理"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dish.db")


def get_db():
    """获取数据库连接（每次调用创建新连接，线程安全）"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db():
    """建表 + 插入预装菜谱数据"""
    conn = get_db()
    cursor = conn.cursor()

    # 菜品表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dishes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            image_url TEXT,
            flavor TEXT DEFAULT '',
            ingredients TEXT DEFAULT '[]',
            difficulty TEXT DEFAULT 'easy',
            description TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 订单表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT NOT NULL,
            dish_id INTEGER NOT NULL,
            quantity INTEGER DEFAULT 1,
            order_date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (dish_id) REFERENCES dishes(id)
        )
    """)

    # 每日汇总表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS daily_summaries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            summary_date DATE NOT NULL,
            total_dishes INTEGER DEFAULT 0,
            total_servings INTEGER DEFAULT 0,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 检查是否已有数据
    cursor.execute("SELECT COUNT(*) FROM dishes")
    count = cursor.fetchone()[0]
    if count == 0:
        from seed_data import seed_dishes
        seed_dishes(conn)

    conn.commit()
    conn.close()
