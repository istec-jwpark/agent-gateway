# ============================================================================
# MCP 프로토콜 구현
# ============================================================================
from typing import Any, Dict, List, Optional
from DatabaseManager import DatabaseManager
from mcp.MCPModel import ToolDefinition, ResourceDefinition

db_manager = DatabaseManager()

def create_tool_definitions() -> List[ToolDefinition]:
    """사용 가능한 도구 목록 생성"""
    return [
        ToolDefinition(
            name="search_users",
            description="사용자 정보를 검색합니다. 사용자명, 이메일, 이름으로 검색할 수 있습니다.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "검색 쿼리 (선택사항)"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "반환할 최대 결과 수 (기본값: 10)",
                        "default": 10
                    }
                },
                "required": []
            }
        ),
        ToolDefinition(
            name="search_products",
            description="제품 정보를 검색합니다. 제품명, 설명, 카테고리로 검색할 수 있습니다.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "검색 쿼리 (선택사항)"
                    },
                    "category": {
                        "type": "string",
                        "description": "카테고리 필터 (선택사항)"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "반환할 최대 결과 수 (기본값: 10)",
                        "default": 10
                    }
                },
                "required": []
            }
        ),
        ToolDefinition(
            name="search_orders",
            description="주문 정보를 검색합니다. 사용자 ID, 주문 상태로 필터링할 수 있습니다.",
            inputSchema={
                "type": "object",
                "properties": {
                    "user_id": {
                        "type": "integer",
                        "description": "사용자 ID (선택사항)"
                    },
                    "status": {
                        "type": "string",
                        "description": "주문 상태 (pending, shipped, completed) (선택사항)"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "반환할 최대 결과 수 (기본값: 10)",
                        "default": 10
                    }
                },
                "required": []
            }
        ),
        ToolDefinition(
            name="get_database_schema",
            description="데이터베이스의 전체 스키마 정보를 반환합니다.",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        )
    ]


def create_resource_definitions() -> List[ResourceDefinition]:
    """사용 가능한 리소스 목록 생성"""
    return [
        ResourceDefinition(
            uri="db://users",
            name="Users Resource",
            description="사용자 테이블의 모든 데이터에 접근합니다."
        ),
        ResourceDefinition(
            uri="db://products",
            name="Products Resource",
            description="제품 테이블의 모든 데이터에 접근합니다."
        ),
        ResourceDefinition(
            uri="db://orders",
            name="Orders Resource",
            description="주문 테이블의 모든 데이터에 접근합니다."
        ),
        ResourceDefinition(
            uri="db://schema",
            name="Database Schema",
            description="데이터베이스의 스키마 정보를 제공합니다."
        )
    ]


def execute_tool(tool_name: str, params: Optional[Dict[str, Any]] = None) -> Any:
    """도구 실행"""
    if not params:
        params = {}
    
    if tool_name == "search_users":
        return db_manager.search_users(
            query=params.get("query"),
            limit=params.get("limit", 10)
        )
    
    elif tool_name == "search_products":
        return db_manager.search_products(
            query=params.get("query"),
            category=params.get("category"),
            limit=params.get("limit", 10)
        )
    
    elif tool_name == "search_orders":
        return db_manager.search_orders(
            user_id=params.get("user_id"),
            status=params.get("status"),
            limit=params.get("limit", 10)
        )
    
    elif tool_name == "get_database_schema":
        return db_manager.get_database_schema()
    
    else:
        raise ValueError(f"Unknown tool: {tool_name}")


def read_resource(resource_uri: str) -> Any:
    """리소스 읽기"""
    if resource_uri == "db://users":
        return db_manager.search_users(limit=100)
    
    elif resource_uri == "db://products":
        return db_manager.search_products(limit=100)
    
    elif resource_uri == "db://orders":
        return db_manager.search_orders(limit=100)
    
    elif resource_uri == "db://schema":
        return db_manager.get_database_schema()
    
    else:
        raise ValueError(f"Unknown resource: {resource_uri}")