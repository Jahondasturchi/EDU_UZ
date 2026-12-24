from django.contrib import admin

from .models import Player, Session


class PlayerInline(admin.TabularInline):
    model = Player
    extra = 0
    fields = ["name", "correct", "score", "finished_at"]
    readonly_fields = fields
    can_delete = False


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ["code", "title", "mode", "status", "created_at"]
    list_filter = ["mode", "status"]
    search_fields = ["code", "title"]
    readonly_fields = ["code", "host_token", "lesson", "questions", "created_at", "started_at", "finished_at"]
    inlines = [PlayerInline]
