from django.contrib import admin
from django.urls import path, include

# --- ACTUALIZACIÓN: AÑADIR ESTAS LÍNEAS ---
from django.conf import settings
from django.conf.urls.static import static
# --- FIN DE LA ACTUALIZACIÓN ---

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_productos.urls')),
]

# --- ACTUALIZACIÓN: AÑADIR ESTE BLOQUE ---
# (Tal como en el proyecto de Artistas)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# --- FIN DE LA ACTUALIZACIÓN ---