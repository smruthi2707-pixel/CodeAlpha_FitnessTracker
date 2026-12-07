
import requests

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend

class BrevoEmailBackend(BaseEmailBackend):

    def send_messages(self, email_messages):
        if not email_messages:
            return 0

        sent_count = 0

        headers = {
            "api-key": settings.BREVO_API_KEY,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        for message in email_messages:

            if not message.to:
                continue

            payload = {
                "sender": {
                    "name": settings.BREVO_SENDER_NAME,
                    "email": settings.BREVO_SENDER_EMAIL,
                },
                "to": [
                    {"email": email}
                    for email in message.to
                ],
                "subject": message.subject,
                "textContent": message.body,
            }

            try:
                response = requests.post(
                    "https://api.brevo.com/v3/smtp/email",
                    headers=headers,
                    json=payload,
                    timeout=10,
                )

                response.raise_for_status()
                sent_count += 1

            except requests.RequestException:
                if not self.fail_silently:
                    raise

        return sent_count