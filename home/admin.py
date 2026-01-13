from django.contrib import admin
from .models import Post, Comment, Like



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('user', 'slug', 'updated')
    search_fields = ('slug', 'user__username')
    list_filter = ('updated',)
    prepopulated_fields = {'slug': ('user', 'body')}
    raw_id_fields = ('user',)
# admin.site.register(Post, PostAdmin)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at', 'is_reply')
    raw_id_fields = ('user', 'post', 'reply')

admin.site.register(Like)