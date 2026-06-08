
from fastapi import FastAPI
from api.Api import router as api_router
from api.Mcp import router as mcp_router

# ============================================================================
# FastAPI 애플리케이션 설정
# ============================================================================

app = FastAPI(
    title="FastAPI MCP Database Server",
    description="FastAPI 기반 MCP 서버 - 내부 DB 데이터 검색 게이트웨이",
    version="1.0.0"
)

app.include_router(api_router)
app.include_router(mcp_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)