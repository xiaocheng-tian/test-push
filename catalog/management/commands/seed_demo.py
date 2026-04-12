from django.core.management.base import BaseCommand

from catalog.models import Album, Artist, Playlist, Song


class Command(BaseCommand):
    help = "Seed initial music content"

    def handle(self, *args, **options):
        if Artist.objects.exists():
            self.stdout.write(self.style.SUCCESS("Initial music data already exists."))
            return

        artists = [
            Artist.objects.create(name="Neon Harbor", genre="City Pop", city="上海", bio="擅长轻盈夜色感的合成器流行音乐。", color="#ff6b81"),
            Artist.objects.create(name="Paper Moon", genre="Indie Folk", city="杭州", bio="以木吉他和温柔女声见长的独立民谣组合。", color="#f7b267"),
            Artist.objects.create(name="Blue Circuit", genre="Electronic", city="深圳", bio="融合电子律动与未来感采样的制作人组合。", color="#4d96ff"),
        ]

        albums = [
            Album.objects.create(title="午夜霓虹", artist=artists[0], release_year=2025, summary="适合夜跑和城市兜风的闪亮合成器作品。", cover_style="pink-night"),
            Album.objects.create(title="慢慢发光", artist=artists[1], release_year=2024, summary="记录日常、旅行和温柔关系的轻民谣专辑。", cover_style="sunrise"),
            Album.objects.create(title="Digital Tide", artist=artists[2], release_year=2026, summary="带有海风和电流感的电子概念作品。", cover_style="blue-wave"),
        ]

        Song.objects.bulk_create(
            [
                Song(title="霓虹退潮", artist=artists[0], album=albums[0], duration="03:46", plays=12840, mood="夜色", is_featured=True),
                Song(title="下个路口见", artist=artists[0], album=albums[0], duration="04:02", plays=10213, mood="浪漫", is_featured=True),
                Song(title="纸飞机落在海边", artist=artists[1], album=albums[1], duration="03:31", plays=8450, mood="治愈", is_featured=True),
                Song(title="晴天留言板", artist=artists[1], album=albums[1], duration="03:56", plays=6992, mood="清晨", is_featured=False),
                Song(title="Silver Pulse", artist=artists[2], album=albums[2], duration="04:18", plays=15620, mood="动感", is_featured=True),
                Song(title="Ocean Signal", artist=artists[2], album=albums[2], duration="05:01", plays=11103, mood="专注", is_featured=False),
            ]
        )

        Playlist.objects.bulk_create(
            [
                Playlist(title="深夜耳机模式", curator="站内编辑", theme="夜晚通勤", description="适合一个人地铁回家、城市散步时循环播放。", accent_color="#ff6b81", song_count=12),
                Playlist(title="清晨咖啡馆", curator="本周推荐", theme="轻松唤醒", description="柔和的民谣和轻电子，很适合早晨写字和读书。", accent_color="#f7b267", song_count=9),
                Playlist(title="周末公路旅行", curator="特辑企划", theme="开车兜风", description="节奏感更强，适合出发、旅行和沿路拍照。", accent_color="#4d96ff", song_count=15),
            ]
        )

        self.stdout.write(self.style.SUCCESS("Initial music data created successfully."))
