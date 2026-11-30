from decimal import Decimal
from datetime import datetime
from src.backend.app.core.emails.base import EmailTemplate
from src.backend.app.core.celery_app import settings
from src.backend.app.bank_account.enums import AccountCurrencyEnum
from src.backend.app.core.logging import get_logger
from src.backend.app.core.utils.number_format import format_currency








logger= get_logger()



class TransferAlertEmail(EmailTemplate):
    template_name = "transfer_alert.html"
    template_name_plain = "transfer_alert.txt"
    subject = "Transfer Noctification"

async def send_transfer_alert(
        *,
        sender_email: str,
        sender_name: str,
        reciever_email: str,
        reciever_name: str,
        sender_account_number: str,
        reciever_account_number: str,
        amount: Decimal,
        converted_amount: Decimal,
        sender_currency: AccountCurrencyEnum,
        reciever_currency:AccountCurrencyEnum,
        exchange_rate: Decimal | None = None,
        conversion_fee: Decimal | None = None,
        description: str,
        refrence: str,
        transaction_date: datetime,
        sender_balance: Decimal,
        reciever_balance: Decimal
        )-> None:
    try: 
        conversion_applied = sender_currency != reciever_currency


        common_details = {
            "transaction_date":transaction_date.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "description": description,
            "refrence":refrence,
            "site_name": settings.SITE_NAME,
            "support_email": settings.SUPPORT_EMAIL
        }

        sender_context={
            **common_details,
            "is_sender": True,
            "user_name": sender_name,
            "counterparty_name":reciever_name,
            "counterparty_account":reciever_account_number,
            "amount": format_currency(amount),
            "currency": sender_currency.value,
            "user_balance": format_currency(sender_balance),
            "conversion_applied": conversion_applied
        }

        if conversion_applied:
            sender_context.update(
                {
                    "converted_amount": format_currency(converted_amount),
                    "exchange_rate": format_currency(exchange_rate) if exchange_rate else "1.00",
                    "conversion_fee": format_currency(conversion_fee) if conversion_fee else "0.00",
                    "to_currency": reciever_currency.value
                }
            )

        reciever_context = {
            **common_details,
            "is_sender": False,
            "user_name": reciever_name,
            "counterparty_name":sender_name,
            "amount": format_currency(converted_amount if conversion_applied else amount),
            "currency": reciever_currency.value,
            "user_balance": format_currency(reciever_balance),
            "conversion_applied": conversion_applied
        }

        if conversion_applied:
            reciever_context.update(
                {
                    "original_amount": format_currency(amount),
                    "exchange_rate": format_currency(exchange_rate) if exchange_rate else "1.00",
                    "from_currency": sender_currency.value
                }
            )

        await TransferAlertEmail.send_email(email_to=sender_email, context=sender_context)
        await TransferAlertEmail.send_email(email_to=reciever_email, context=reciever_context)

        logger.info(
            f"Transfer alert sent successfully. Refrance:{refrence}, "
            f"Sender: {sender_email}, Reciever: {reciever_email}" 
        )

    except Exception as e:
        logger.error(
            f"Failed to send transfer alerts.Refrence: {refrence}, Error: {str(e)}"
        )
        raise
