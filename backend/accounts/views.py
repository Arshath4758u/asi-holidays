from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from packages.models import Package

from .models import SavedTrip

User = get_user_model()


def _user_json(u):
    return {"name": u.first_name, "email": u.email}


def _clean_email(value):
    return str(value or "").strip().lower()[:254]


class RegisterView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "account"

    def post(self, request):
        name = str(request.data.get("name", ""))[:120].strip()
        email = _clean_email(request.data.get("email"))
        password = str(request.data.get("password", ""))
        errors = {}
        if len(name) < 2:
            errors["name"] = ["Please enter your name."]
        if "@" not in email or "." not in email.split("@")[-1]:
            errors["email"] = ["Enter a valid email address."]
        elif User.objects.filter(username=email).exists():
            errors["email"] = ["An account with this email already exists. Sign in instead."]
        candidate = User(username=email, email=email, first_name=name)
        try:
            validate_password(password, user=candidate)
        except ValidationError as exc:
            errors["password"] = list(exc.messages)
        if errors:
            return Response(errors, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=email, email=email, first_name=name, password=password)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": _user_json(user)}, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "account"

    def post(self, request):
        email = _clean_email(request.data.get("email"))
        password = str(request.data.get("password", ""))
        user = authenticate(request, username=email, password=password)
        if user is None or not user.is_active:
            return Response({"detail": ["Email or password is not correct."]}, status=status.HTTP_400_BAD_REQUEST)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": _user_json(user)})


class LogoutView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        Token.objects.filter(user=request.user).delete()
        return Response({"ok": True})


class MeView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(_user_json(request.user))

    def patch(self, request):
        name = str(request.data.get("name", ""))[:120].strip()
        if len(name) < 2:
            return Response({"name": ["Please enter your name."]}, status=status.HTTP_400_BAD_REQUEST)
        request.user.first_name = name
        request.user.save(update_fields=["first_name"])
        return Response(_user_json(request.user))


def _trip_json(t):
    p = t.package
    return {"slug": p.slug, "title": p.title, "destination": p.destination, "summary": p.summary,
            "duration_label": p.duration_label or (f"{p.duration_days} days" if p.duration_days else "")}


class SavedTripsView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        trips = SavedTrip.objects.filter(user=request.user, package__is_published=True).select_related("package")
        return Response([_trip_json(t) for t in trips])

    def post(self, request):
        package = Package.objects.filter(slug=str(request.data.get("slug", "")), is_published=True).first()
        if package is None:
            return Response({"slug": ["That trip is not available."]}, status=status.HTTP_404_NOT_FOUND)
        SavedTrip.objects.get_or_create(user=request.user, package=package)
        return Response({"ok": True}, status=status.HTTP_201_CREATED)


class SavedTripDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request, slug):
        SavedTrip.objects.filter(user=request.user, package__slug=slug).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
