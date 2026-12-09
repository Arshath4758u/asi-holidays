from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from growth.views import robots_txt, sitemap_xml
from reports.views import dashboard as reports_dashboard

admin.site.site_header = "ASI Global Travel Admin"
admin.site.site_title = "ASI Global Travel"
admin.site.index_title = "Packages and enquiries"

urlpatterns = [
    path("admin/reports/", reports_dashboard),
    path("admin/", admin.site.urls),
    path("api/", include("packages.urls")),
    path("api/", include("enquiries.urls")),
    path("api/", include("content.urls")),
    path("api/", include("ai.urls")),
    path("api/", include("trips.urls")),
    path("api/", include("trust.urls")),
    path("api/", include("growth.urls")),
    path("api/", include("leave.urls")),
    path("api/", include("pricing.urls")),
    path("api/", include("international.urls")),
    path("api/", include("accounts.urls")),
    path("sitemap.xml", sitemap_xml),
    path("robots.txt", robots_txt),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
