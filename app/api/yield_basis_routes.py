from fastapi import APIRouter, Header, HTTPException, Request, status
from app import logger
from app.service.general_service_functions import verify_signature, decrypt_field
from app.model.yield_basis import (
    AvailableSpaceRequest,
    AvailableSpaceResponse,
)
from app.service.yield_basis_service_functions import yield_basis_calculate_available_space

router = APIRouter()

@router.post(
    "/available_space",
    response_model=AvailableSpaceResponse
)
async def available_space_endpoint(
    request: Request,
    x_api_key: str = Header(..., alias="X-API-Key"),
    x_signature: str = Header(..., alias="X-Signature"),
    x_timestamp: str = Header(..., alias="X-Timestamp"),
):
    """
    Secure endpoint with authentication and encrypted request data for checking actual pool space in Yield basis
    """
    try:
        # Read raw body for signature verification
        body = await request.body()

        # Verify signature
        if not verify_signature(x_api_key, x_signature, x_timestamp, body):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication",
            )

        # Parse request
        body_data = AvailableSpaceRequest.model_validate_json(body)
        # Decrypt sensitive fields
        token = decrypt_field(body_data.token)

        logger.info(f"Processing request for token: {token}")
    
        result = yield_basis_calculate_available_space(token)
        return AvailableSpaceResponse(status="success", **result)
    
    except Exception as e:
        logger.error(f"Available space request failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )

@router.get("/health")
async def health_check_endpoint():
    return {"status": "healthy", "service": "yield-basis"}