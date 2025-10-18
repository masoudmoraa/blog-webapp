from django.contrib import admin
from .models import Post



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('user', 'slug', 'updated')
    search_fields = ('slug', 'user__username')
    list_filter = ('updated',)
    prepopulated_fields = {'slug': ('user', 'body')}
    raw_id_fields = ('user',)
# admin.site.register(Post, PostAdmin)