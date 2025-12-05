from fastapi.responses import JSONResponse
from fastapi import APIRouter

from project.performance import benchmark
view = APIRouter()


@view.get("/", response_class=JSONResponse)
async def home() -> JSONResponse:
    """Home Page

    Returns:
        JSONResponse: A simple status and message.
    """
    message = {"status": "success", "message": "Hello World!"}
    return JSONResponse(content=message)

@view.get("/health", response_class=JSONResponse)
async def health_check() -> JSONResponse:
    """Health Check

    Returns:
        JSONResponse: Server health status.
    """
    return JSONResponse(content={"status": "ok"})

@view.get("/benchmark", response_class=JSONResponse)
async def benchmark_check() -> JSONResponse:
    """Benchmark Check

    Returns:
        JSONResponse: Benchmark Result.
    """
    result = benchmark.benchmark_QPS_QPC()

    if result:
        return JSONResponse(content={"status": "ok"})

    return JSONResponse(content={"status": "failed"})
