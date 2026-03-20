import os
import shutil
import json
import time
from datetime import datetime
import logging

# パスの設定
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# ログディレクトリの作成
os.makedirs(LOG_DIR, exist_ok=True)

# ロギングの設定
log_filename = os.path.join(LOG_DIR, f"organize_log_{datetime.now().strftime('%Y%m%d')}.txt")
logging.basicConfig(
    filename=log_filename,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def load_config():
    """設定ファイルを読み込む"""
    if not os.path.exists(CONFIG_PATH):
        logging.error(f"Config file not found: {CONFIG_PATH}")
        return None
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        logging.error(f"Failed to load config: {e}")
        return None

def get_target_folder(ext, config):
    """拡張子から移動先のフォルダ名を特定する"""
    ext = ext.lower()
    for folder, extensions in config.get("extensions_mapping", {}).items():
        if ext in extensions:
            return folder
    return config.get("default_folder", "Others")

def get_unique_filename(destination_folder, filename):
    """ファイルが重複した場合、連番付きの新しいファイル名を返す"""
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    while os.path.exists(os.path.join(destination_folder, new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1
    return new_filename

def main():
    logging.info("--- ダウンロードフォルダの整理を開始します ---")
    config = load_config()
    if not config:
        return
    
    # ダウンロードフォルダのパス取得（必要に応じて環境変数を使用）
    source_folder = config.get("source_folder")
    if "yusuk" not in source_folder: # 安全のためのフォールバック
        source_folder = os.path.expanduser("~/Downloads")
        
    if not source_folder or not os.path.exists(source_folder):
        logging.error(f"Source folder not found: {source_folder}")
        return
        
    delay_hours = config.get("delay_hours", 24)
    current_time = time.time()
    
    ignore_extensions = config.get("ignore_extensions", [])
    ignore_files = config.get("ignore_files", [])
    
    # 整理先フォルダ自体は移動・対象から外すためのリスト
    managed_folders = set(config.get("extensions_mapping", {}).keys())
    managed_folders.add(config.get("default_folder", "Others"))
    managed_folders.add(config.get("folder_destination", "Folders"))
    
    moved_count = 0
    error_count = 0
    
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)
        
        # 整理先のフォルダ自身は移動させない
        if filename in managed_folders:
            continue
            
        # 特定のファイル/フォルダはスキップ
        if filename in ignore_files:
            continue
            
        # ダウンロード（または更新）からの経過時間をチェック
        mtime = os.path.getmtime(file_path)
        hours_passed = (current_time - mtime) / 3600
        if hours_passed < delay_hours:
            continue
            
        if os.path.isdir(file_path):
            # フォルダの場合は「Folders」へ
            target_folder_name = config.get("folder_destination", "Folders")
        else:
            _, ext = os.path.splitext(filename)
            
            # 特定の拡張子はスキップ（ダウンロード中のファイルなど）
            if ext.lower() in ignore_extensions:
                continue
                
            # 移動先フォルダを決定
            target_folder_name = get_target_folder(ext, config)
        target_folder_path = os.path.join(source_folder, target_folder_name)
        
        # 移動先フォルダが存在しない場合は作成
        os.makedirs(target_folder_path, exist_ok=True)
        
        # 重複ファイル名の処理をして移動
        new_filename = get_unique_filename(target_folder_path, filename)
        target_path = os.path.join(target_folder_path, new_filename)
        
        try:
            shutil.move(file_path, target_path)
            logging.info(f"Moved: {filename} -> {target_folder_name}/{new_filename}")
            moved_count += 1
        except Exception as e:
            logging.error(f"Failed to move {filename}: {e}")
            error_count += 1
            
    logging.info(f"--- 整理が完了しました。移動数: {moved_count}, エラー: {error_count} ---")
    
if __name__ == "__main__":
    main()
