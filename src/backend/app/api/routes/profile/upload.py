from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from src.backend.app.api.services.profile import (
    initiate_image_upload, update_profile_image_url
)
from src.backend.app.user_profile.schema import ImageTypeSchema
from src.backend.app.core.celery_app import celery_app
from src.backend.app.api.routes.auth.deps import CurrentUser
from src.backend.app.core.utils.image import validate_image
from src.backend.app.core.db import get_session
from src.backend.app.core.logging import get_logger

router = APIRouter(prefix="/profile")

logger= get_logger()

@router.post("/upload/{image_type}", status_code=status.HTTP_202_ACCEPTED)
async def upload_profile_image(
    image_type: ImageTypeSchema,
    current_user: CurrentUser,
    file:UploadFile= File(...),
)-> dict:
    try:
        file_content = await file.read()
        is_valid, error_message = validate_image(file_content)

        if not is_valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"status":"error", "message":error_message}
            )
        task_id = initiate_image_upload(
            file_content,
            image_type,
            file.content_type or "application/octet-stream",
            current_user.id
        )

        return {
            "message":"Image upload scheduled",
            "task_id": task_id,
            "status":"pending"
        }
    except HTTPException as http_ex:
        raise http_ex
    except Exception as e:
        logger.error(f"Failed to process image upload: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "status":"error",
                "message":"Failed to process image upload"}
        )


@router.get("/upload/{task_id}/status", status_code=status.HTTP_200_OK)
async def get_upload_status(
    task_id: str,
    current_user: CurrentUser,
    session: AsyncSession = Depends(get_session)

)-> dict:
    try:
        task = celery_app.AsyncResult(task_id)

        if task.ready():
            if task.successful():
                result = task.get()
                logger.debug(f"Task result: {result}")

                if not isinstance(result, dict):
                    raise ValueError(f"Unexepected result type: {type(result)}")

                if not result.get("url") or not result.get("image_type"):
                    raise ValueError("Missing required fields in task result")

                await update_profile_image_url(
                    user_id=current_user.id,
                    image_type=ImageTypeSchema(result["image_type"]),
                    image_url=result["url"],
                    session= session
                )

                return {
                    "status": "completed",
                    "image_url": result["url"],
                    "thumbnail_url":result.get("thumbnail_url"),
                    "image_type": result["image_type"]
                }
            else:
                error = str(task.result) if task.result else "Unknown error occurred"
                return {"status":"failed", "error":error}
        return {"status":"pending", "task_id": task_id}
    except ValueError as ve:
        logger.error(f"Validation error in ulpoad status: {ve}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status":"error",
                "message":str(ve)
            }
        )
    except Exception as e:
        logger.error(f"Failed to get upload status: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "status":"error","message": "Failed to get upload status"
            }
        )
    
