"""URLConf used only by glyphviewer package tests."""

from django.urls import include, path

urlpatterns = [
    path("glyphviewer/", include("glyphviewer.urls")),
]
