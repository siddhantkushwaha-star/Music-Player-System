from django.contrib import admin
from django.urls import path, include
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("Songs.urls")),
]

# ✅ Add static files URL patterns
urlpatterns += staticfiles_urlpatterns()

# ✅ Add media files URL patterns (for uploaded songs/images)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
