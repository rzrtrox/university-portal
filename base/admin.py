from django.contrib import admin
from .models import Profile, Post, Follow, Comment, Story, Club, Event, EventRegistration, ProfileBackground


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("username", "program", "semester", "gender", "relationship_status", "created_at")

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("profile", "created_at")

@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ("follower", "following", "created_at")

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("post", "author", "parent", "created_at")

@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ("event", "participant", "registered_at")

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ("profile", "caption", "created_at")


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "created_at")


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "description", "date", "location", "thumbnail", "created_at")

@admin.register(ProfileBackground)
class ProfileBackground(admin.ModelAdmin):
    list_display = ("name",)