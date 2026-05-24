"""从百度下载真实美食图片到本地，更新数据库为本地URL"""
import sqlite3
import os
import shutil
import time
import tempfile
from icrawler.builtin import BaiduImageCrawler

DB_PATH = "dish.db"
STATIC_DIR = "static/images"

os.makedirs(STATIC_DIR, exist_ok=True)


def download_image(dish_id, dish_name, save_path):
    """用百度搜图下载一张菜品图片"""
    tmp_dir = tempfile.mkdtemp()
    try:
        crawler = BaiduImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=1,
            storage={"root_dir": tmp_dir},
        )
        # 搜索 "菜名 家常菜 美食"
        crawler.crawl(
            keyword=f"{dish_name} 家常菜",
            max_num=1,
            min_size=(200, 200),
        )
        # 找下载的文件
        for f in os.listdir(tmp_dir):
            src = os.path.join(tmp_dir, f)
            if os.path.isfile(src) and os.path.getsize(src) > 1000:
                shutil.move(src, save_path)
                return True
        return False
    except Exception as e:
        print(f"    error: {e}")
        return False
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    dishes = conn.execute("SELECT id, name FROM dishes").fetchall()
    total = len(dishes)
    success = 0

    print(f"Total: {total} dishes, downloading via Baidu image search...\n")

    for i, dish in enumerate(dishes):
        dish_id = dish["id"]
        dish_name = dish["name"]
        tmp_path = os.path.join(STATIC_DIR, f"{dish_id}_tmp.jpg")
        final_path = os.path.join(STATIC_DIR, f"{dish_id}.jpg")

        print(f"[{i+1}/{total}] {dish_name} ... ", end="", flush=True)

        if download_image(dish_id, dish_name, tmp_path):
            # 重命名为正式文件名
            if os.path.exists(final_path):
                os.remove(final_path)
            os.rename(tmp_path, final_path)
            local_url = f"/static/images/{dish_id}.jpg"
            conn.execute(
                "UPDATE dishes SET image_url = ? WHERE id = ?",
                (local_url, dish_id),
            )
            conn.commit()
            success += 1
            size_kb = os.path.getsize(final_path) // 1024
            print(f"OK ({size_kb}KB)")
        else:
            # 清理可能的临时文件
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            print("FAIL (keeping current)")

        time.sleep(2)

    conn.close()
    print(f"\nDone! {success}/{total} dishes downloaded.")


if __name__ == "__main__":
    main()
