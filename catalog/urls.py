from django.http import JsonResponse
from django.urls import path

from . import views


def health(_request):
    return JsonResponse({"status": "ok", "service": "Pulse Music"})


urlpatterns = [
    path("", views.home, name="home"),
    path("songs/", views.song_list, name="songs"),
    path("artists/", views.artist_list, name="artists"),
    path("playlists/", views.playlist_list, name="playlists"),
    path("contact/", views.contact, name="contact"),
    path("health/", health, name="health"),
]
