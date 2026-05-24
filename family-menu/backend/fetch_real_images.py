"""通过 Bing 图片搜索获取真实美食图片 URL 并更新数据库"""
import sqlite3
import re
import time
import requests

DB_PATH = "dish.db"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}

def search_bing_image(keyword):
    url = "https://cn.bing.com/images/search"
    params = {"q": keyword, "first": 1}
    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            return None
        matches = re.findall(
            r'murl&quot;:&quot;(https?://[^&]+?\.(?:jpg|jpeg|png|webp))',
            resp.text
        )
        if matches:
            return matches[0]
        return None
    except Exception as e:
        print(f"    request error: {e}")
        return None


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    dishes = conn.execute("SELECT id, name FROM dishes").fetchall()
    total = len(dishes)
    success = 0

    print(f"Total: {total} dishes, starting Bing image search...\n")

    for i, dish in enumerate(dishes):
        dish_id = dish["id"]
        dish_name = dish["name"]
        query = f"{dish_name} 家常菜"

        image_url = search_bing_image(query)
        if image_url:
            conn.execute(
                "UPDATE dishes SET image_url = ? WHERE id = ?",
                (image_url, dish_id),
            )
            conn.commit()
            success += 1
            short_url = image_url[:80] + "..." if len(image_url) > 80 else image_url
            print(f"[{i+1}/{total}] OK {dish_name} -> {short_url}")
        else:
            print(f"[{i+1}/{total}] -- {dish_name} -> no result, keeping placeholder")

        time.sleep(2)

    conn.close()
    print(f"\nDone! {success}/{total} dishes updated with real images.")


if __name__ == "__main__":
    main()
