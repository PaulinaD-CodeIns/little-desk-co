from django.contrib import admin

from .models import DeskBoard


@admin.register(DeskBoard)
class DeskBoardAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'owner',
        'created_at',
        'updated_at'
    )
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'description', 'owner__username')
    filter_horizontal = ('products',)
    readonly_fields = ('created_at', 'updated_at')
