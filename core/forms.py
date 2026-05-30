from django import forms

from allauth.mfa.base.forms import AuthenticateForm, ReauthenticateForm


class CustomAuthenticateForm(AuthenticateForm):
    code = forms.CharField(
        label="Código de verificación",
        help_text="Introduce el código de 6 dígitos de tu app autenticadora.",
        widget=forms.TextInput(
            attrs={
                "placeholder": "000000",
                "autocomplete": "one-time-code",
                "autofocus": True,
                "inputmode": "numeric",
                "maxlength": "6",
            }
        ),
    )


class CustomReauthenticateForm(ReauthenticateForm):
    code = forms.CharField(
        label="Código de verificación",
        help_text="Introduce el código de 6 dígitos de tu app autenticadora.",
        widget=forms.TextInput(
            attrs={
                "placeholder": "000000",
                "autocomplete": "one-time-code",
                "autofocus": True,
                "inputmode": "numeric",
                "maxlength": "6",
            }
        ),
    )
