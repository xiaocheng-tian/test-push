from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=120, unique=True)
    genre = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    bio = models.TextField()
    color = models.CharField(max_length=20, default="#8a5cf6")

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=120)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="albums")
    release_year = models.PositiveIntegerField()
    summary = models.TextField()
    cover_style = models.CharField(max_length=120, default="sunset")

    class Meta:
        ordering = ["-release_year", "title"]
        unique_together = ("title", "artist")

    def __str__(self):
        return f"{self.title} - {self.artist.name}"


class Song(models.Model):
    title = models.CharField(max_length=120)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="songs")
    album = models.ForeignKey(Album, on_delete=models.SET_NULL, null=True, blank=True, related_name="songs")
    duration = models.CharField(max_length=20)
    plays = models.PositiveIntegerField(default=0)
    mood = models.CharField(max_length=60)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-is_featured", "-plays", "title"]

    def __str__(self):
        return self.title


class Playlist(models.Model):
    title = models.CharField(max_length=120)
    curator = models.CharField(max_length=80)
    theme = models.CharField(max_length=80)
    description = models.TextField()
    accent_color = models.CharField(max_length=20, default="#ff6b81")
    song_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class Message(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    subject = models.CharField(max_length=120)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"
