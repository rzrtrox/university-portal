from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class ProfileBackground(models.Model):
    name = models.CharField(max_length=100)

    image = models.ImageField(
        upload_to="profile_backgrounds/"
    )

    category = models.CharField(
        max_length=50,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
class Profile(models.Model):
    GENDER = [
        ("M", "Male"),
        ("F", "Female"),
        ("O", "Other"),
    ]
    RELATIONSHIP = [
        ("single", "Single"),
        ("taken", "In Relationship"),
        ("complicated", "It's Complicated"),
        ("private", "Prefer not to say"),
    ]
    f_name = models.CharField(max_length=100, blank=True,null=True)
    l_name = models.CharField(max_length=100, blank=True,null=True)
    username = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    profile_pic = models.ImageField(upload_to="profile_pic/",blank=True, null=True)
    background = models.ForeignKey(ProfileBackground,on_delete=models.SET_NULL,null=True,blank=True,related_name="profiles"
)
    bio = models.TextField(blank=True)
    birth_date = models.DateField(null=True, blank=True)
    program = models.CharField(max_length=100, blank=True)
    semester = models.PositiveSmallIntegerField()
    gender = models.CharField(
        max_length=1,
        choices=GENDER
    )
    relationship_status = models.CharField(
        max_length=20,
        choices=RELATIONSHIP,
        default="private"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    @property
    def avatar_url(self):
        if self.profile_pic:
            try:
                return self.profile_pic.url
            except Exception:
                pass
        return "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=300&q=80"

    def __str__(self):
        return self.username.username



class Post(models.Model):
    CATEGORY_CHOICES = [
        ("campus_life", "Campus Life"),
        ("achievement", "Achievement"),
        ("event", "Event"),
        ("announcement", "Announcement"),
        ("question", "Question"),
        ("lost_found", "Lost & Found"),
        ("help", "Help / Discussion"),
        ("general", "General"),
    ]

    profile = models.ForeignKey(Profile, on_delete=models.CASCADE,related_name="posts")
    caption = models.TextField(blank=True)
    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="general"
    )
    image = models.ImageField(upload_to="posts/images/",blank=True,null=True)
    video = models.FileField(upload_to="posts/videos/",blank=True,null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    likes = models.ManyToManyField(Profile,related_name="liked_posts",blank=True)

    @property
    def display_time(self):
        if hasattr(self, "_display_time"):
            return self._display_time
        from django.utils.timesince import timesince
        return timesince(self.created_at) + " ago"

    @display_time.setter
    def display_time(self, value):
        self._display_time = value

    def __str__(self):
        return f"{self.profile.username.username} - {self.caption[:20]}"

    

class Follow(models.Model):
    follower = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name="following")
    following = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name="followers")

    STATUS_CHOICES = [
        ("accepted", "Accepted"),
        ("pending", "Pending"),
    ]

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="accepted"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["follower", "following"],
                name="unique_follow_relationship"
            ),
        ]

    def __str__(self):
        return f"{self.follower} follows {self.following}"




class Comment(models.Model):
    post = models.ForeignKey(
        'Post',
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        'Profile',
        on_delete=models.CASCADE,
        related_name='comments'
    )

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )

    content = models.TextField(max_length=1000)

    likes = models.ManyToManyField(
        'Profile',
        blank=True,
        related_name='liked_comments'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.author} commented on Post {self.post.id}"


class Story(models.Model):
    profile = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name="stories"
    )
    image = models.ImageField(upload_to="stories/images/", blank=True, null=True)
    video = models.FileField(upload_to="stories/videos/", blank=True, null=True)
    caption = models.CharField(max_length=255, blank=True)
    viewers = models.ManyToManyField(
        Profile,
        blank=True,
        related_name="viewed_stories"
    )
    likes = models.ManyToManyField(
        Profile,
        blank=True,
        related_name="liked_stories"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"Story by {self.profile} at {self.created_at}"



class Club(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    members = models.ManyToManyField(Profile, related_name="clubs")
    admin = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="admin_clubs")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name



class Event(models.Model):
    title = models.CharField(max_length=255)
    thumbnail = models.ImageField(upload_to="events/thumbnail/", blank=True, null=True)
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name="events")
    description = models.TextField()
    body = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



class EventRegistration(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="registrations"
    )

    participant = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name="event_registrations"
    )

    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["event", "participant"],
                name="unique_event_registration"
            )
        ]

    def __str__(self):
        return f"{self.participant} - {self.event.title}"



