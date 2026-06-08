# ============================================================================
# 데이터베이스 관리
# ============================================================================
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

class DatabaseManager:
    """SQLite 데이터베이스 관리 클래스"""
    
    def __init__(self, db_path: str = "./db/sample.db"):
        self.db_path = Path(__file__).parent / db_path
    
    def get_connection(self):
        """데이터베이스 연결 반환"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def search_users(self, query: Optional[str] = None, limit: int = 10) -> List[Dict]:
        """사용자 검색"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if query:
            sql = """
                SELECT * FROM users 
                WHERE username LIKE ? OR email LIKE ? OR full_name LIKE ?
                LIMIT ?
            """
            pattern = f"%{query}%"
            cursor.execute(sql, (pattern, pattern, pattern, limit))
        else:
            sql = "SELECT * FROM users LIMIT ?"
            cursor.execute(sql, (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def search_products(self, query: Optional[str] = None, category: Optional[str] = None, 
                       limit: int = 10) -> List[Dict]:
        """제품 검색"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        sql = "SELECT * FROM products WHERE 1=1"
        params = []
        
        if query:
            sql += " AND (name LIKE ? OR description LIKE ?)"
            pattern = f"%{query}%"
            params.extend([pattern, pattern])
        
        if category:
            sql += " AND category = ?"
            params.append(category)
        
        sql += f" LIMIT {limit}"
        
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def search_orders(self, user_id: Optional[int] = None, status: Optional[str] = None,
                     limit: int = 10) -> List[Dict]:
        """주문 검색"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        sql = """
            SELECT o.*, u.username, p.name as product_name, p.price
            FROM orders o
            JOIN users u ON o.user_id = u.id
            JOIN products p ON o.product_id = p.id
            WHERE 1=1
        """
        params = []
        
        if user_id is not None:
            sql += " AND o.user_id = ?"
            params.append(user_id)
        
        if status:
            sql += " AND o.status = ?"
            params.append(status)
        
        sql += f" LIMIT {limit}"
        
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def get_database_schema(self) -> Dict[str, Any]:
        """데이터베이스 스키마 정보 반환"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 테이블 목록 조회
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        schema = {}
        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            schema[table_name] = [
                {
                    "name": col[1],
                    "type": col[2],
                    "notnull": col[3],
                    "default": col[4],
                    "pk": col[5]
                }
                for col in columns
            ]
        
        conn.close()
        return schema