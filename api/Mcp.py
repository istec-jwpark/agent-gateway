import json
from datetime import datetime
import asyncio
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from mcp.McpProtocol import *

# ============================================================================
# SSE (Server-Sent Events) 엔드포인트 - MCP 양방향 통신
# ============================================================================
router = APIRouter()

async def mcp_sse_generator():
    """MCP SSE 제너레이터"""
    # 초기화 메시지 전송
    init_message = {
        "jsonrpc": "2.0",
        "method": "initialize",
        "params": {
            "protocolVersion": "2026-06-08",
            "capabilities": {
                "tools": {},
                "resources": {},
                "prompts": {}
            },
            "clientInfo": {
                "name": "FastAPI MCP Server",
                "version": "1.0.0"
            }
        }
    }
    
    yield f"data: {json.dumps(init_message, ensure_ascii=False)}\n\n"
    
    # 서버 정보 메시지 전송
    server_info = {
        "jsonrpc": "2.0",
        "method": "server_info",
        "params": {
            "name": "FastAPI MCP Database Server",
            "version": "1.0.0",
            "tools": [tool.model_dump() for tool in create_tool_definitions()],
            "resources": [resource.model_dump() for resource in create_resource_definitions()]
        }
    }
    
    yield f"data: {json.dumps(server_info, ensure_ascii=False)}\n\n"
    
    # 연결 유지
    try:
        while True:
            await asyncio.sleep(30)
            # 하트비트 메시지
            heartbeat = {
                "jsonrpc": "2.0",
                "method": "heartbeat",
                "params": {
                    "timestamp": datetime.now().isoformat()
                }
            }
            yield f"data: {json.dumps(heartbeat, ensure_ascii=False)}\n\n"
    except asyncio.CancelledError:
        pass

@router.get("/mcp/sse", tags=["MCP"])
async def mcp_sse():
    """MCP SSE 엔드포인트 - 양방향 통신"""
    return StreamingResponse(
        mcp_sse_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )