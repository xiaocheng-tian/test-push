from django.contrib import messages
from django.db.models import Count
from django.shortcuts import redirect, render

from .forms import MessageForm
from .models import Album, Artist, Message, Playlist, Song


def home(request):
    stats = {
        "artists": Artist.objects.count(),
        "albums": Album.objects.count(),
        "songs": Song.objects.count(),
        "playlists": Playlist.objects.count(),
    }
    featured_songs = Song.objects.select_related("artist", "album").filter(is_featured=True)[:4]
    playlists = Playlist.objects.all()[:3]
    latest_albums = Album.objects.select_related("artist").all()[:3]
    return render(
        request,
        "catalog/home.html",
        {
            "stats": stats,
            "featured_songs": featured_songs,
            "playlists": playlists,
            "latest_albums": latest_albums,
        },
    )


def song_list(request):
    keyword = request.GET.get("q", "").strip()
    songs = Song.objects.select_related("artist", "album")
    if keyword:
        songs = songs.filter(title__icontains=keyword)
    return render(request, "catalog/songs.html", {"songs": songs, "keyword": keyword})


def artist_list(request):
    artists = Artist.objects.annotate(song_total=Count("songs"), album_total=Count("albums"))
    return render(request, "catalog/artists.html", {"artists": artists})


def playlist_list(request):
    playlists = Playlist.objects.all()
    return render(request, "catalog/playlists.html", {"playlists": playlists})


def contact(request):
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "留言已经发布到音乐留言墙。")
            return redirect("contact")
    else:
        form = MessageForm()

    recent_messages = Message.objects.all()[:5]
    return render(
        request,
        "catalog/contact.html",
        {"form": form, "recent_messages": recent_messages},
    )
