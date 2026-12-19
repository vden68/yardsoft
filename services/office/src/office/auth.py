from typing import Annotated
from urllib.parse import urlencode

from authlib.integrations.starlette_client import OAuth
from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import RedirectResponse

from .config import get_settings

settings = get_settings()

oauth = OAuth()
oauth.register(
    name="keycloak",
    client_id=settings.oidc_client_id,
    client_secret=settings.oidc_client_secret,
    server_metadata_url=f"{settings.oidc_issuer}/.well-known/openid-configuration",
    # The Keycloak client requires PKCE (pkce.code.challenge.method=S256 in the realm).
    client_kwargs={"scope": "openid profile email", "code_challenge_method": "S256"},
)

router = APIRouter()


class LoginRequired(Exception):
    pass


def current_user(request: Request) -> dict:
    user = request.session.get("user")
    if user is None:
        raise LoginRequired
    if not set(user["roles"]) & set(settings.allowed_roles):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Недостаточно прав")
    return user


CurrentUser = Annotated[dict, Depends(current_user)]


@router.get("/login")
async def login(request: Request):
    return await oauth.keycloak.authorize_redirect(request, request.url_for("auth_callback"))


@router.get("/auth/callback")
async def auth_callback(request: Request):
    token = await oauth.keycloak.authorize_access_token(request)
    claims = token["userinfo"]
    request.session["user"] = {
        "sub": claims["sub"],
        "name": claims.get("name") or claims.get("preferred_username"),
        "email": claims.get("email"),
        # Realm roles are put into the ID token by the "realm roles" mapper of the client.
        "roles": claims.get("roles", []),
    }
    request.session["id_token"] = token["id_token"]
    return RedirectResponse(request.url_for("index"))


@router.get("/logout")
async def logout(request: Request):
    id_token = request.session.get("id_token")
    request.session.clear()
    metadata = await oauth.keycloak.load_server_metadata()
    params = {"post_logout_redirect_uri": str(request.url_for("index"))}
    if id_token:
        params["id_token_hint"] = id_token
    return RedirectResponse(f"{metadata['end_session_endpoint']}?{urlencode(params)}")
