from ninja import NinjaAPI
from ninja import Schema

api = NinjaAPI()


@api.get("/hello")
def hello(request, name):
    return f"Hello {name}"


class UserSchema(Schema):
    username: str
    email: str
    first_name: str
    last_name: str


class Error(Schema):
    message: str


@api.get("/me", response={200: UserSchema, 403: Error})
def me(request):
    if not request.user.is_authenticated:
        return 403, {"message": "Please sign in first"}
    return request.user
