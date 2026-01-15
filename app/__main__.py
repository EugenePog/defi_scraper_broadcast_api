from app import logger
from fastapi import FastAPI
import uvicorn
from app.config import configuration
from app.api.yield_basis_routes import router as yield_basis_router

def create_broadcast_app() -> FastAPI:
    app = FastAPI(title=configuration.PROJECT_NAME)

    app.include_router(
        yield_basis_router,
        prefix="/yield-basis",
        tags=["Yield Basis"],
    )

    return app

broadcast_app = create_broadcast_app()


if __name__ == "__main__":
    try:
        uvicorn.run(
            broadcast_app, 
            host=configuration.API_HOST_IP_YIELD_BASIS, 
            port=configuration.API_PORT_YIELD_BASIS
            )
        
    except KeyboardInterrupt:
        logger.info(f"{configuration.PROJECT_NAME} stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)