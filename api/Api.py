import json
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, HTTPException, Query
from DatabaseManager import DatabaseManager
from mcp.MCPModel import MCPRequest, MCPResponse
from mcp.McpProtocol import create_resource_definitions, create_tool_definitions, execute_tool, read_resource

router = APIRouter()
db_manager = DatabaseManager()

@router.get("/", tags=["Info"])
async def root():
    """서버 정보"""
    return {
        "name": "FastAPI MCP Database Server",
        "version": "1.0.0",
        "description": "FastAPI 기반 MCP 서버 - 내부 DB 데이터 검색 게이트웨이",
        "endpoints": {
            "info": "/",
            "health": "/health",
            "mcp_sse": "/mcp/sse",
            "tools_list": "/api/tools",
            "resources_list": "/api/resources",
            "search_users": "/api/search/users",
            "search_products": "/api/search/products",
            "search_orders": "/api/search/orders"
        }
    }
@router.get("/health", tags=["Info"])
async def health_check():
    """헬스 체크"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@router.get("/api/tools", tags=["MCP"])
async def list_tools():
    """사용 가능한 도구 목록 반환"""
    tools = create_tool_definitions()
    return {
        "tools": [tool.model_dump() for tool in tools]
    }


@router.get("/api/resources", tags=["MCP"])
async def list_resources():
    """사용 가능한 리소스 목록 반환"""
    resources = create_resource_definitions()
    return {
        "resources": [resource.model_dump() for resource in resources]
    }


@router.post("/api/tools/call", tags=["MCP"])
async def call_tool(request: MCPRequest):
    """도구 호출"""
    try:
        if request.method not in ["tools/call", "search_users", "search_products", "search_orders", "get_database_schema"]:
            # 메서드가 도구명인 경우 처리
            tool_name = request.method.replace("tools/", "") if request.method.startswith("tools/") else request.method
        else:
            tool_name = request.method
        
        result = execute_tool(tool_name, request.params)
        
        return MCPResponse(
            jsonrpc="2.0",
            id=request.id,
            result={
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(result, ensure_ascii=False, indent=2)
                    }
                ]
            }
        ).model_dump(exclude_none=True)
    
    except Exception as e:
        return MCPResponse(
            jsonrpc="2.0",
            id=request.id,
            error={
                "code": -32603,
                "message": str(e)
            }
        ).model_dump(exclude_none=True)


@router.get("/api/resources/read", tags=["MCP"])
async def read_resource_endpoint(uri: str = Query(..., description="리소스 URI")):
    """리소스 읽기"""
    try:
        result = read_resource(uri)
        return {
            "uri": uri,
            "content": [
                {
                    "type": "text",
                    "text": json.dumps(result, ensure_ascii=False, indent=2)
                }
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
# ============================================================================
# 편의 검색 엔드포인트
# ============================================================================

@router.get("/api/search/users", tags=["Search"])
async def search_users(
    query: Optional[str] = Query(None, description="검색 쿼리"),
    limit: int = Query(10, description="반환할 최대 결과 수")
):
    """사용자 검색"""
    results = db_manager.search_users(query=query, limit=limit)
    return {
        "count": len(results),
        "results": results
    }


@router.get("/api/search/products", tags=["Search"])
async def search_products(
    query: Optional[str] = Query(None, description="검색 쿼리"),
    category: Optional[str] = Query(None, description="카테고리 필터"),
    limit: int = Query(10, description="반환할 최대 결과 수")
):
    """제품 검색"""
    results = db_manager.search_products(query=query, category=category, limit=limit)
    return {
        "count": len(results),
        "results": results
    }


@router.get("/api/search/orders", tags=["Search"])
async def search_orders(
    user_id: Optional[int] = Query(None, description="사용자 ID"),
    status: Optional[str] = Query(None, description="주문 상태"),
    limit: int = Query(10, description="반환할 최대 결과 수")
):
    """주문 검색"""
    results = db_manager.search_orders(user_id=user_id, status=status, limit=limit)
    return {
        "count": len(results),
        "results": results
    }