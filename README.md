# Pulse Music

一个基于 `Django + SQLite` 的多页面音乐网站，包含首页、歌曲库、歌手页、推荐歌单和留言交流页。

## 网站内容

- 首页展示歌曲、歌手、专辑和歌单概览
- 歌曲库支持按关键词搜索歌曲
- 歌手页展示音乐人信息与作品数量
- 歌单页展示不同主题下的精选歌单
- 留言页支持分享听歌感受与交流推荐

## 页面路由

- `/` 首页
- `/songs/` 歌曲库
- `/artists/` 歌手页
- `/playlists/` 推荐歌单
- `/contact/` 留言交流
- `/health/` 健康检查

## 数据初始化

项目默认使用 SQLite，自带迁移文件与初始音乐数据。初始化时会执行：

1. `python manage.py migrate`
2. `python manage.py seed_demo`
3. `python manage.py collectstatic --noinput`
4. `gunicorn music_hub.wsgi:application`

## 本地运行

```bash
cd examples/django-music-demo
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 0.0.0.0:8000
```

## 可选环境变量

```env
PORT=8000
DEBUG=false
DJANGO_SECRET_KEY=your-secret-key
```
