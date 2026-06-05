from django.contrib import admin
from .models import User, Election, Candidate, Post, Vote

# Register your models here.

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role')
    list_filter = ('role',)
    search_fields = ('username', 'email')

@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'start_time', 'end_time', 'created_by')
    list_filter = ('status',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'election')

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'election', 'status', 'created_at')
    list_filter = ('status',)
    actions = ['approve_candidates', 'reject_candidates']

    def approve_candidates(self, request, queryset):
        queryset.update(status='approved')
    approve_candidates.short_description = "Approve selected candidates"

    def reject_candidates(self, request, queryset):
        queryset.update(status='rejected')
    reject_candidates.short_description = "Reject selected candidates"

admin.site.register(Vote)