"""AI 生成美食图片并存入本地 — 使用免费的 Pollinations.ai"""
import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "dish.db"
STATIC_DIR = "static/images"

os.makedirs(STATIC_DIR, exist_ok=True)

def generate_image(dish_name, save_path):
    """用 Pollinations.ai 生成图片并保存"""
    # 中文+英文混合 prompt，效果更好
    prompt = f"{dish_name} Chinese home cooking food photography, appetizing, high quality, warm lighting, top view"
    encoded = urllib.parse.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded}?width=600&height=450&nologo=true"

    try:
        resp = requests.get(url, timeout=60)
        if resp.status_code == 200 and len(resp.content) > 1000:
            with open(save_path, "wb") as f:
                f.write(resp.content)
            return True
        else:
            print(f"    bad response: status={resp.status_code}, size={len(resp.content)}")
            return False
    except Exception as e:
        print(f"    generation error: {e}")
        return False


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    dishes = conn.execute("SELECT id, name FROM dishes").fetchall()
    total = len(dishes)
    success = 0

    print(f"Total: {total} dishes, generating AI images via Pollinations.ai...\n")

    for i, dish in enumerate(dishes):
        dish_id = dish["id"]
        dish_name = dish["name"]
        filename = f"{dish_id}.jpg"
        save_path = os.path.join(STATIC_DIR, filename)

        # 跳过已存在的
        if os.path.exists(save_path):
            print(f"[{i+1}/{total}] SKIP {dish_name} (exists)")
            success += 1
            continue

        print(f"[{i+1}/{total}] {dish_name} ... ", end="", flush=True)

        if generate_image(dish_name, save_path):
            # 更新数据库为本地 URL
            local_url = f"/static/images/{filename}"
            conn.execute(
                "UPDATE dishes SET image_url = ? WHERE id = ?",
                (local_url, dish_id),
            )
            conn.commit()
            success += 1
            file_size = os.path.getsize(save_path) // 1024
            print(f"OK ({file_size}KB)")
        else:
            print("FAIL (keeping current)")

        time.sleep(3)  # 免费 API 限速

    conn.close()
    print(f"\nDone! {success}/{total} dishes have AI-generated images.")


if __name__ == "__main__":
    main()
