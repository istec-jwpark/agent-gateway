# ============================================================================
# 데이터 모델 정의
# ============================================================================
from typing import Any, Dict, List, Optional
from datetime import datetime
from pydantic import BaseModel, Field

class MCPRequest(BaseModel):
    """MCP 요청 모델"""
    jsonrpc: str = "2.0"
    id: int
    method: str
    params: Optional[Dict[str, Any]] = None


class MCPResponse(BaseModel):
    """MCP 응답 모델"""
    jsonrpc: str = "2.0"
    id: int
    result: Optional[Dict[str, Any]] = None
    error: Optional[Dict[str, Any]] = None


class ToolDefinition(BaseModel):
    """도구 정의 모델"""
    name: str
    description: str
    inputSchema: Dict[str, Any]


class ResourceDefinition(BaseModel):
    """리소스 정의 모델"""
    uri: str
    name: str
    description: str
    mimeType: str = "application/json"