from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend


class EmailOrUsernameBackend(ModelBackend):

    def authenticate(
        self, request, username=None,
        password=None, **kwargs
    ):

        User = get_user_model()

        if username is None:
            username = kwargs.get(User.USERNAME_FIELD)

        if username is None or password is None:
            return None

        try:
            user = User.objects.get(username=username)

        except User.DoesNotExist:

            try:
                user = User.objects.get(
                    email__iexact=username,
                    profile__email_verified=True,
                    profile__verified_email__iexact=username,
                )

            except (
                User.DoesNotExist,
                User.MultipleObjectsReturned,
            ):
                User().set_password(password)
                return None

        if (
            user.check_password(password)
            and self.user_can_authenticate(user)
        ):
            return user

        return None