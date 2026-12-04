from django.contrib import admin
from django.urls import path, include
from django.http import Http404, HttpResponse, JsonResponse
from django.conf import settings
from django.conf.urls.static import static
from django.views.decorators.cache import cache_control
from django.views.decorators.http import require_GET
from pathlib import Path
import json

# Android App Links (Zoiko Broadband app, com.zoikobroadband.app): lets email-verification
# links (/api/accounts/verify/...) open in the app. Must be served with HTTP 200,
# Content-Type application/json and no redirect. Fingerprints live in core/assetlinks.json.
# Read per request, so a missing or broken file gives a 404 here instead of stopping the API.
_ASSETLINKS_FILE = Path(__file__).resolve().parent / "assetlinks.json"


@require_GET
@cache_control(public=True, max_age=3600)
def assetlinks(request):
    try:
        data = json.loads(_ASSETLINKS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Http404("assetlinks.json not configured")
    return JsonResponse(data, safe=False)


def home(request):
    return HttpResponse("Zoikobroadband Django API is running")

urlpatterns = [
    path('', home),  # 👈 ROOT URL
    path('.well-known/assetlinks.json', assetlinks),
    path('admin/', admin.site.urls),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('api/blog/', include('apps.blog.api_urls', namespace='blog_api')),
    path('api/', include('apps.bundle_requests.urls')),
    path('api/business-broadband/', include('apps.business_broadband.urls')),
    path("api/digital-lines/",include("apps.digital_lines.urls")),
    path("api/faults/",include("apps.fault.urls")),
    path('api/products/', include('apps.products.api_urls', namespace='products_api')),
    path("api/v1/plans/", include("apps.plans.urls", namespace="plans")),
    path('api/accounts/', include('apps.accounts.urls')),
    path("api/v1/order/", include("apps.orders.urls")),

    path("api/v1/", include("apps.coupons.api_urls")),
    path('api/contact/', include('apps.contact.urls')),
    path('api/newsletter/', include('apps.newsletter.urls')),
    path('jobs/', include('apps.jobs.urls')),

    path('search/', include('apps.search.urls')),

    path("api/v1/", include("apps.orders.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
