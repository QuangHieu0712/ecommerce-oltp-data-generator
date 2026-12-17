import os
from pathlib import Path
from dotenv import load_dotenv

# Xác định thư mục gốc của project
BASE_DIR = Path(__file__).resolve().parent.parent

# Đọc thông tin từ file .env
load_dotenv(BASE_DIR / ".env")

# Cấu hình kết nối PostgreSQL
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}