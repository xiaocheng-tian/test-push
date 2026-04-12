from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Artist",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, unique=True)),
                ("genre", models.CharField(max_length=80)),
                ("city", models.CharField(max_length=80)),
                ("bio", models.TextField()),
                ("color", models.CharField(default="#8a5cf6", max_length=20)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Message",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=120)),
                ("content", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Playlist",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("curator", models.CharField(max_length=80)),
                ("theme", models.CharField(max_length=80)),
                ("description", models.TextField()),
                ("accent_color", models.CharField(default="#ff6b81", max_length=20)),
                ("song_count", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["title"]},
        ),
        migrations.CreateModel(
            name="Album",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("release_year", models.PositiveIntegerField()),
                ("summary", models.TextField()),
                ("cover_style", models.CharField(default="sunset", max_length=120)),
                ("artist", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="albums", to="catalog.artist")),
            ],
            options={"ordering": ["-release_year", "title"], "unique_together": {("title", "artist")}},
        ),
        migrations.CreateModel(
            name="Song",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("duration", models.CharField(max_length=20)),
                ("plays", models.PositiveIntegerField(default=0)),
                ("mood", models.CharField(max_length=60)),
                ("is_featured", models.BooleanField(default=False)),
                ("album", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="songs", to="catalog.album")),
                ("artist", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="songs", to="catalog.artist")),
            ],
            options={"ordering": ["-is_featured", "-plays", "title"]},
        ),
    ]
