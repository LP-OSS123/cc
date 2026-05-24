"""家庭菜单 API 服务 — FastAPI 主入口"""
import hashlib
import json
import os
from datetime import date, datetime
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from database import init_db, get_db
from models import DishCreate, DishUpdate, OrderCreate, OrderUpdate, UserRegister, ChefAuth

# 厨师密码（简单起见存环境变量或文件，默认 123456）
CHEF_PASSWORD = os.environ.get("CHEF_PASSWORD", "123456")

# API 基础 URL（部署时通过环境变量设置，如 https://xxx.ngrok-free.app）
# 未设置时返回相对路径，由前端根据 apiBase 自行拼接
BASE_URL = os.environ.get("BASE_URL", "").rstrip("/")


def resolve_url(path):
    """将相对路径拼接为完整URL，兼容旧数据中的绝对URL"""
    if not path:
        return ""
    if path.startswith("http://") or path.startswith("https://"):
        return path
    if BASE_URL:
        return f"{BASE_URL}/{path.lstrip('/')}"
    return path


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="家庭菜单 API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件服务（AI 生成的图片等）
app.mount("/static", StaticFiles(directory="static"), name="static")

# ── 辅助函数 ──

def row_to_dict(row):
    """将 sqlite3.Row 转为普通 dict"""
    return dict(row) if row else None


def today():
    return date.today().isoformat()


def require_chef(password: str):
    if password != CHEF_PASSWORD:
        raise HTTPException(status_code=403, detail="密码错误，仅厨师可操作")


# ═══════════════ 菜品 API ═══════════════

@app.get("/api/dishes")
def list_dishes(category: str = Query(None)):
    """获取菜品列表，可选按分类筛选"""
    conn = get_db()
    if category:
        rows = conn.execute(
            "SELECT * FROM dishes WHERE category = ? ORDER BY id", (category,)
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM dishes ORDER BY id").fetchall()
    dishes = [row_to_dict(r) for r in rows]
    conn.close()
    for d in dishes:
        d["image_url"] = resolve_url(d.get("image_url", ""))
    return {"data": dishes, "total": len(dishes)}


@app.get("/api/dishes/{dish_id}")
def get_dish(dish_id: int):
    """获取单个菜品详情"""
    conn = get_db()
    row = conn.execute("SELECT * FROM dishes WHERE id = ?", (dish_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="菜品不存在")
    dish = row_to_dict(row)
    dish["image_url"] = resolve_url(dish.get("image_url", ""))
    return {"data": dish}


@app.post("/api/dishes")
def add_dish(dish: DishCreate, password: str = Query(...)):
    """添加新菜品（厨师权限）"""
    require_chef(password)
    conn = get_db()
    cursor = conn.execute(
        """INSERT INTO dishes (name, category, image_url, flavor, ingredients, difficulty, description)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (dish.name, dish.category, dish.image_url, dish.flavor,
         dish.ingredients, dish.difficulty, dish.description),
    )
    conn.commit()
    dish_id = cursor.lastrowid
    row = conn.execute("SELECT * FROM dishes WHERE id = ?", (dish_id,)).fetchone()
    conn.close()
    dish = row_to_dict(row)
    dish["image_url"] = resolve_url(dish.get("image_url", ""))
    return {"data": dish}


@app.put("/api/dishes/{dish_id}")
def update_dish(dish_id: int, dish: DishUpdate, password: str = Query(...)):
    """编辑菜品（厨师权限）"""
    require_chef(password)
    conn = get_db()
    existing = conn.execute("SELECT * FROM dishes WHERE id = ?", (dish_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="菜品不存在")

    # 只更新非空字段
    updates = {}
    for field in ["name", "category", "image_url", "flavor", "ingredients", "difficulty", "description"]:
        val = getattr(dish, field)
        if val is not None:
            updates[field] = val

    if updates:
        set_clause = ", ".join(f"{k} = ?" for k in updates)
        conn.execute(
            f"UPDATE dishes SET {set_clause} WHERE id = ?",
            (*updates.values(), dish_id),
        )
        conn.commit()

    row = conn.execute("SELECT * FROM dishes WHERE id = ?", (dish_id,)).fetchone()
    conn.close()
    dish = row_to_dict(row)
    dish["image_url"] = resolve_url(dish.get("image_url", ""))
    return {"data": dish}


@app.delete("/api/dishes/{dish_id}")
def delete_dish(dish_id: int, password: str = Query(...)):
    """删除菜品（厨师权限）"""
    require_chef(password)
    conn = get_db()
    existing = conn.execute("SELECT * FROM dishes WHERE id = ?", (dish_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="菜品不存在")
    conn.execute("DELETE FROM dishes WHERE id = ?", (dish_id,))
    conn.commit()
    conn.close()
    return {"message": "删除成功"}


@app.get("/api/categories")
def list_categories():
    """获取所有分类列表"""
    from seed_data import CATEGORY_NAMES
    conn = get_db()
    rows = conn.execute(
        "SELECT category, COUNT(*) as count FROM dishes GROUP BY category"
    ).fetchall()
    conn.close()
    result = []
    for r in rows:
        result.append({
            "category": r["category"],
            "name": CATEGORY_NAMES.get(r["category"], r["category"]),
            "count": r["count"],
        })
    return {"data": result}


# ═══════════════ 点菜 API ═══════════════

@app.post("/api/orders")
def create_order(order: OrderCreate):
    """提交点菜"""
    conn = get_db()
    dish = conn.execute("SELECT * FROM dishes WHERE id = ?", (order.dish_id,)).fetchone()
    if not dish:
        conn.close()
        raise HTTPException(status_code=404, detail="菜品不存在")
    conn.execute(
        "INSERT INTO orders (user_name, dish_id, quantity, order_date) VALUES (?, ?, ?, ?)",
        (order.user_name, order.dish_id, order.quantity, order.order_date or today()),
    )
    conn.commit()
    conn.close()
    return {"message": "点菜成功"}


@app.get("/api/orders")
def list_orders(
    order_date: str = Query(None),
    user_name: str = Query(None),
):
    """查询订单（可按日期、用户筛选）"""
    conn = get_db()
    query = """
        SELECT o.*, d.name as dish_name, d.category as dish_category, d.image_url as dish_image
        FROM orders o
        JOIN dishes d ON o.dish_id = d.id
        WHERE 1=1
    """
    params = []
    if order_date:
        query += " AND o.order_date = ?"
        params.append(order_date)
    if user_name:
        query += " AND o.user_name = ?"
        params.append(user_name)
    query += " ORDER BY o.created_at DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    orders = [row_to_dict(r) for r in rows]
    for o in orders:
        o["dish_image"] = resolve_url(o.get("dish_image", ""))
    return {"data": orders}


@app.put("/api/orders/{order_id}")
def update_order(order_id: int, update: OrderUpdate):
    """修改点菜份数"""
    conn = get_db()
    existing = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="订单不存在")
    conn.execute("UPDATE orders SET quantity = ? WHERE id = ?", (update.quantity, order_id))
    conn.commit()
    conn.close()
    return {"message": "修改成功"}


@app.delete("/api/orders/{order_id}")
def delete_order(order_id: int):
    """删除某条点菜"""
    conn = get_db()
    existing = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="订单不存在")
    conn.execute("DELETE FROM orders WHERE id = ?", (order_id,))
    conn.commit()
    conn.close()
    return {"message": "已删除"}


# ═══════════════ 汇总 API ═══════════════

@app.get("/api/summary")
def daily_summary(order_date: str = Query(None)):
    """获取当日汇总"""
    dt = order_date or today()
    conn = get_db()
    rows = conn.execute("""
        SELECT o.*, d.name as dish_name, d.category as dish_category,
               d.ingredients as dish_ingredients, d.image_url as dish_image
        FROM orders o
        JOIN dishes d ON o.dish_id = d.id
        WHERE o.order_date = ?
        ORDER BY o.user_name, d.category
    """, (dt,)).fetchall()
    conn.close()

    data = [row_to_dict(r) for r in rows]
    for d in data:
        d["dish_image"] = resolve_url(d.get("dish_image", ""))
    return {
        "data": data,
        "total_orders": len(data),
        "total_servings": sum(r["quantity"] for r in data),
        "date": dt,
    }


@app.get("/api/summary/shopping-list")
def shopping_list(order_date: str = Query(None)):
    """生成采购清单（按食材分类汇总，自动去重合并）"""
    dt = order_date or today()
    conn = get_db()
    rows = conn.execute("""
        SELECT o.quantity, o.user_name, d.name, d.category, d.ingredients
        FROM orders o
        JOIN dishes d ON o.dish_id = d.id
        WHERE o.order_date = ?
    """, (dt,)).fetchall()
    conn.close()

    # 按食材合并去重，统计总共需要多少
    ingredient_dishes = {}  # {食材: [{菜名, 份数, 用户}]}
    for r in rows:
        try:
            ingredients = json.loads(r["ingredients"])
        except (json.JSONDecodeError, TypeError):
            ingredients = []
        for ing in ingredients:
            if ing not in ingredient_dishes:
                ingredient_dishes[ing] = []
            ingredient_dishes[ing].append({
                "dish_name": r["name"],
                "quantity": r["quantity"],
                "user": r["user_name"],
            })

    # 按食材类别分组（简单归类）
    MEAT_KEYWORDS = ["肉", "排", "鸡", "鸭", "牛", "羊", "猪", "肥牛", "火腿", "腊肠", "腊肉", "排骨", "里脊", "五花"]
    VEGGIE_KEYWORDS = ["菜", "椒", "葱", "蒜", "姜", "豆", "瓜", "茄", "菇", "笋", "薯", "萝卜", "玉米", "西芹", "芹", "花", "苗", "耳", "海带", "洋葱", "土豆", "包菜", "生菜", "番茄", "西兰", "油", "荸", "藕"]
    SEAFOOD_KEYWORDS = ["鱼", "虾", "蟹", "蛤", "贝", "扇贝", "鱿"]
    STAPLE_KEYWORDS = ["米", "面", "粉", "饭"]
    SEASONING_KEYWORDS = ["盐", "糖", "酱", "醋", "油", "酒", "蚝油", "生抽", "老抽", "淀粉", "花椒", "辣椒", "孜然", "八角", "桂皮", "豆豉", "豆瓣", "照烧", "奥尔良", "蒸肉", "米粉", "黄酱", "甜面", "酸汤"]

    groups = {"肉类": [], "蔬菜": [], "海鲜": [], "主食": [], "调料": [], "其他": []}

    for ing, dish_list in ingredient_dishes.items():
        total_qty = sum(d["quantity"] for d in dish_list)
        entry = {"ingredient": ing, "total_quantity": total_qty, "dishes": dish_list}

        if any(k in ing for k in MEAT_KEYWORDS):
            groups["肉类"].append(entry)
        elif any(k in ing for k in SEAFOOD_KEYWORDS):
            groups["海鲜"].append(entry)
        elif any(k in ing for k in STAPLE_KEYWORDS):
            groups["主食"].append(entry)
        elif any(k in ing for k in SEASONING_KEYWORDS):
            groups["调料"].append(entry)
        elif any(k in ing for k in VEGGIE_KEYWORDS):
            groups["蔬菜"].append(entry)
        else:
            groups["其他"].append(entry)

    # 过滤空组
    groups = {k: v for k, v in groups.items() if v}

    return {"data": groups, "date": dt}


# ═══════════════ 用户 API ═══════════════

@app.post("/api/users/register")
def register_user(user: UserRegister):
    """注册昵称（其实只是验证非空）"""
    if not user.user_name or not user.user_name.strip():
        raise HTTPException(status_code=400, detail="昵称不能为空")
    return {"message": "注册成功", "user_name": user.user_name.strip()}


@app.get("/api/users")
def list_users():
    """获取所有点过菜的用户列表"""
    conn = get_db()
    rows = conn.execute("SELECT DISTINCT user_name FROM orders ORDER BY user_name").fetchall()
    conn.close()
    return {"data": [r["user_name"] for r in rows]}


# ═══════════════ 厨师认证 ═══════════════

@app.post("/api/auth/chef")
def auth_chef(auth: ChefAuth):
    """验证厨师密码"""
    if auth.password == CHEF_PASSWORD:
        return {"success": True, "message": "验证通过"}
    raise HTTPException(status_code=403, detail="密码错误")


# ═══════════════ 菜品占位图服务 ═══════════════

# 按分类给不同底色（暖色系代表食物）
CATEGORY_COLORS = {
    "classic_meat": "#d35400",
    "quick_stir": "#e67e22",
    "vegetable": "#27ae60",
    "cold_dish": "#16a085",
    "soup": "#e74c3c",
    "seafood": "#2980b9",
    "staple": "#f39c12",
    "trending": "#8e44ad",
}


@app.get("/api/placeholder/{dish_id}.svg")
@app.get("/api/placeholder/{dish_id}")
def placeholder_image(dish_id: int):
    """为菜品生成 SVG 占位图（分类底色 + 菜名 + 食材图标）"""
    conn = get_db()
    row = conn.execute("SELECT name, category FROM dishes WHERE id = ?", (dish_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="菜品不存在")

    dish_name = row["name"]
    category = row["category"]
    color = CATEGORY_COLORS.get(category, "#e74c3c")

    # 取菜名前两个字作为图标文字
    icon_text = dish_name[:2] if len(dish_name) >= 2 else dish_name

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:{color};stop-opacity:1"/>
      <stop offset="100%" style="stop-color:{color}dd;stop-opacity:1"/>
    </linearGradient>
  </defs>
  <rect width="400" height="300" fill="url(#bg)" rx="12"/>
  <rect x="130" y="80" width="140" height="140" rx="70" fill="rgba(255,255,255,0.2)"/>
  <text x="200" y="170" text-anchor="middle" dominant-baseline="central"
        font-family="Microsoft YaHei, PingFang SC, sans-serif"
        font-size="56" fill="white" font-weight="bold">{icon_text}</text>
  <text x="200" y="260" text-anchor="middle" dominant-baseline="central"
        font-family="Microsoft YaHei, PingFang SC, sans-serif"
        font-size="20" fill="rgba(255,255,255,0.85)">{dish_name}</text>
</svg>'''
    return Response(content=svg, media_type="image/svg+xml")


@app.post("/api/fix-images")
def fix_image_urls(base: str = Query(None)):
    """将所有菜品图片链接更新为占位图接口（base 为后端访问地址，如 https://xxx.ngrok-free.app）"""
    if not base:
        base = os.environ.get("BASE_URL", "")
    if not base:
        raise HTTPException(status_code=400, detail="请提供 base 参数或设置 BASE_URL 环境变量，例如: ?base=https://xxx.ngrok-free.app")
    conn = get_db()
    dishes = conn.execute("SELECT id FROM dishes").fetchall()
    for d in dishes:
        url = f"{base.rstrip('/')}/api/placeholder/{d['id']}"
        conn.execute("UPDATE dishes SET image_url = ? WHERE id = ?", (url, d["id"]))
    conn.commit()
    conn.close()
    return {"message": f"已更新 {len(dishes)} 道菜品的图片链接", "base": base.rstrip('/')}


# ═══════════════ 根路径 ═══════════════

@app.get("/")
def root():
    return {
        "name": "家庭菜单 API",
        "version": "1.0.0",
        "docs": "/docs",
        "categories": "/api/categories",
        "dishes": "/api/dishes",
    }
