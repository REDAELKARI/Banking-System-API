import uuid
from src.backend.app.core.config import settings
from src.backend.app.core.emails.base import EmailTemplate
from src.backend.app.auth.utils import create_password_reset_token


class PasswordResetEmail(EmailTemplate):
    template_name="reset_password.html"
    template_name_plain="reset_password.txt"
    subject= "Reset Your Password"


async def send_password_reset_email(
        email: str, id: uuid.UUID
) -> None:
    reset_token = create_password_reset_token(id)

    reset_url = (
        f"{settings.API_BASE_URL}"
        f"{settings.API_V1_STR}/auth/reset-password/{reset_token}"
    )

    context = {
        "reset_url": reset_url,
        "expiry_time": settings.PASSWORD_RESET_TOKEN_EXPIRATION_MINUTES,
        "site_name": settings.SITE_NAME,
        "support_email":settings.SUPPORT_EMAIL
    }

    await PasswordResetEmail.send_email(email_to=email, context=context)
    