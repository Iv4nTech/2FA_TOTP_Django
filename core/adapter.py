from allauth.mfa.adapter import DefaultMFAAdapter


class CustomMFAAdapter(DefaultMFAAdapter):

    def get_totp_issuer(self) -> str:
        return "Mi App Demo"

    def get_totp_label(self, user) -> str:
        return f"{user.username} @ Mi App Demo"
