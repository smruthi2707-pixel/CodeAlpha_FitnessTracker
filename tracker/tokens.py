from django.contrib.auth.tokens import PasswordResetTokenGenerator


class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):

    key_salt = "tracker.tokens.EmailVerificationTokenGenerator"

    def _make_hash_value(self, user, timestamp):

        profile = getattr(user, 'profile', None)

        return (
            f"{user.pk}"
            f"{timestamp}"
            f"{user.is_active}"
            f"{user.email}"
            f"{user.password}"
            f"{getattr(profile, 'email_verified', False)}"
            f"{getattr(profile, 'verification_pending', False)}"
            f"{getattr(profile, 'verified_email', '')}"
        )


email_verification_token = EmailVerificationTokenGenerator()