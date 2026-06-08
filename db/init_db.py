
"""
데이터베이스 스키마 정의 및 샘플 데이터 생성
"""

import sqlite3
from pathlib import Path

# 데이터베이스 파일 경로
DB_PATH = Path(__file__).parent / "sample.db"

def init_database():
    """데이터베이스 초기화 및 샘플 데이터 생성"""
    
    # 기존 데이터베이스 삭제 (테스트용)
    if DB_PATH.exists():
        DB_PATH.unlink()
    
    # 데이터베이스 연결
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 사용자 테이블 생성
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            department TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # 제품 테이블 생성
    cursor.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            stock INTEGER DEFAULT 0,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # 주문 테이블 생성
    cursor.execute("""
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            total_price REAL NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)
    
    # 샘플 사용자 데이터 삽입
    users_data = [
        ("john_doe", "john@example.com", "John Doe", "Engineering"),
        ("jane_smith", "jane@example.com", "Jane Smith", "Marketing"),
        ("bob_wilson", "bob@example.com", "Bob Wilson", "Sales"),
        ("alice_johnson", "alice@example.com", "Alice Johnson", "Engineering"),
        ("charlie_brown", "charlie@example.com", "Charlie Brown", "HR"),
    ]
    
    cursor.executemany("""
        INSERT INTO users (username, email, full_name, department)
        VALUES (?, ?, ?, ?)
    """, users_data)
    
    # 샘플 제품 데이터 삽입
    products_data = [
        ("Laptop", "High-performance laptop", 1299.99, 15, "Electronics"),
        ("Mouse", "Wireless mouse", 29.99, 100, "Accessories"),
        ("Keyboard", "Mechanical keyboard", 149.99, 50, "Accessories"),
        ("Monitor", "27-inch 4K monitor", 399.99, 20, "Electronics"),
        ("Headphones", "Noise-cancelling headphones", 199.99, 30, "Electronics"),
    ]
    
    cursor.executemany("""
        INSERT INTO products (name, description, price, stock, category)
        VALUES (?, ?, ?, ?, ?)
    """, products_data)
    
    # 샘플 주문 데이터 삽입
    orders_data = [
        (1, 1, 1, 1299.99, "completed"),
        (2, 2, 2, 59.98, "completed"),
        (3, 3, 1, 149.99, "pending"),
        (1, 4, 1, 399.99, "shipped"),
        (4, 5, 2, 399.98, "pending"),
    ]
    
    cursor.executemany("""
        INSERT INTO orders (user_id, product_id, quantity, total_price, status)
        VALUES (?, ?, ?, ?, ?)
    """, orders_data)
    
    # 변경사항 커밋 및 연결 종료
    conn.commit()
    conn.close()
    
    print(f"✓ 데이터베이스 초기화 완료: {DB_PATH}")
    print(f"  - users 테이블: {len(users_data)}개 레코드")
    print(f"  - products 테이블: {len(products_data)}개 레코드")
    print(f"  - orders 테이블: {len(orders_data)}개 레코드")

if __name__ == "__main__":
    init_database()