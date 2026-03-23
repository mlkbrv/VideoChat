import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from channels.sessions import SessionMiddlewareStack  # Добавь этот импорт
import signaling.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'videocalls.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": SessionMiddlewareStack(  # Оберни всё здесь
        AuthMiddlewareStack(
            URLRouter(
                signaling.routing.websocket_urlpatterns
            )
        )
    ),
})