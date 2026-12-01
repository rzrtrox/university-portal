import os
import sys
import random
from pathlib import Path
from datetime import timedelta

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "campusconnect.settings")
import django
django.setup()

from django.contrib.auth.models import User
from base.models import Profile, Post, Comment, Follow, Story
from django.utils import timezone

print("Starting University Database Seeding...")

# Ensure existing users password is also set to 1234
for existing_u in User.objects.all():
    existing_u.set_password("1234")
    existing_u.save()

# ==========================================
# 1. STUDENTS PROFILE DATA (22 STUDENTS)
# ==========================================
STUDENTS_DATA = [
    {
        "username": "aarav_mehta",
        "first_name": "Aarav",
        "last_name": "Mehta",
        "email": "aarav.mehta@campus.edu",
        "program": "Computer Science",
        "semester": 5,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Building full-stack apps & drinking too much iced matcha 🍵💻 | GDSC Core Member",
        "profile_pic": "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "ananya_iyer",
        "first_name": "Ananya",
        "last_name": "Iyer",
        "email": "ananya.iyer@campus.edu",
        "program": "Data Science",
        "semester": 3,
        "gender": "F",
        "relationship_status": "taken",
        "bio": "Stats nerd 📊 | Part-time campus coffee addict | ACM women in tech lead 🚀",
        "profile_pic": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "zack_miller",
        "first_name": "Zachary",
        "last_name": "Miller",
        "email": "zack.miller@campus.edu",
        "program": "Mechanical Engineering",
        "semester": 6,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Formula Student driver & CAD enthusiast 🏎️🔧 | Always at the workshop garage",
        "profile_pic": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "priya_patel",
        "first_name": "Priya",
        "last_name": "Patel",
        "email": "priya.patel@campus.edu",
        "program": "Biotechnology",
        "semester": 4,
        "gender": "F",
        "relationship_status": "complicated",
        "bio": "Genetics lab by day, indie playlists by night 🧬🎧 | Bio-club lead",
        "profile_pic": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "lucas_silva",
        "first_name": "Lucas",
        "last_name": "Silva",
        "email": "lucas.silva@campus.edu",
        "program": "Architecture",
        "semester": 7,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Espresso, blueprints & late studio drafts 🏛️📐 | Architecture Society VP",
        "profile_pic": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "maya_chen",
        "first_name": "Maya",
        "last_name": "Chen",
        "email": "maya.chen@campus.edu",
        "program": "Psychology",
        "semester": 2,
        "gender": "F",
        "relationship_status": "single",
        "bio": "Behavioral science major 🧠 | Peer mentor & plant mom 🪴 | Catch me in the library",
        "profile_pic": "https://images.unsplash.com/photo-1517841905240-472988babdf9?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "rohan_verma",
        "first_name": "Rohan",
        "last_name": "Verma",
        "email": "rohan.verma@campus.edu",
        "program": "AI & Robotics",
        "semester": 5,
        "gender": "M",
        "relationship_status": "taken",
        "bio": "Teaching neural nets to play campus games 🤖⚡ | Hackathon junkie",
        "profile_pic": "https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "chloe_adams",
        "first_name": "Chloe",
        "last_name": "Adams",
        "email": "chloe.adams@campus.edu",
        "program": "Journalism & Media",
        "semester": 4,
        "gender": "F",
        "relationship_status": "single",
        "bio": "Campus Chronicle head editor 📰🎙️ | Pitch me your campus stories!",
        "profile_pic": "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "dev_sharma",
        "first_name": "Dev",
        "last_name": "Sharma",
        "email": "dev.sharma@campus.edu",
        "program": "Electrical Engineering",
        "semester": 6,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Microcontrollers & modular synths 🎛️⚡ | Music society guitarist 🎸",
        "profile_pic": "https://images.unsplash.com/photo-1492562080023-ab3db95bfbce?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "sophia_kim",
        "first_name": "Sophia",
        "last_name": "Kim",
        "email": "sophia.kim@campus.edu",
        "program": "Business Administration",
        "semester": 3,
        "gender": "F",
        "relationship_status": "taken",
        "bio": "FinTech & venture enthusiast 📈 | Debate society treasurer 💼",
        "profile_pic": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "kabir_das",
        "first_name": "Kabir",
        "last_name": "Das",
        "email": "kabir.das@campus.edu",
        "program": "Economics",
        "semester": 4,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Macroeconomics & campus cricket all-rounder 🏏📈 | Always hungry",
        "profile_pic": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "emily_watson",
        "first_name": "Emily",
        "last_name": "Watson",
        "email": "emily.watson@campus.edu",
        "program": "Graphic Design",
        "semester": 5,
        "gender": "F",
        "relationship_status": "single",
        "bio": "UI/UX obsessed ✨ Typography nerd | Student union design lead 🎨",
        "profile_pic": "https://images.unsplash.com/photo-1519742866993-66d3cfef4bbd?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "samir_khan",
        "first_name": "Samir",
        "last_name": "Khan",
        "email": "samir.khan@campus.edu",
        "program": "Cybersecurity",
        "semester": 6,
        "gender": "M",
        "relationship_status": "single",
        "bio": "CTF player 🛡️ | Linux kernel fan | Night owl coder 💻👾",
        "profile_pic": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "tanya_bose",
        "first_name": "Tanya",
        "last_name": "Bose",
        "email": "tanya.bose@campus.edu",
        "program": "Environmental Studies",
        "semester": 3,
        "gender": "F",
        "relationship_status": "single",
        "bio": "Campus sustainability initiative lead 🌿 | Weekend trekking club 🏔️",
        "profile_pic": "https://images.unsplash.com/photo-1567532939604-b6b5b0db2604?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "leo_martinez",
        "first_name": "Leo",
        "last_name": "Martinez",
        "email": "leo.martinez@campus.edu",
        "program": "Civil Engineering",
        "semester": 5,
        "gender": "M",
        "relationship_status": "taken",
        "bio": "Structural engineering & campus intramural basketball point guard 🏀📐",
        "profile_pic": "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "sneha_reddy",
        "first_name": "Sneha",
        "last_name": "Reddy",
        "email": "sneha.reddy@campus.edu",
        "program": "Aerospace Engineering",
        "semester": 7,
        "gender": "F",
        "relationship_status": "single",
        "bio": "Rocket propulsion club VP 🚀 | Astronomy nights organizer ✨🔭",
        "profile_pic": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "noah_taylor",
        "first_name": "Noah",
        "last_name": "Taylor",
        "email": "noah.taylor@campus.edu",
        "program": "Film & Photography",
        "semester": 4,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Directing student short films 🎬 | 35mm film captures of campus life 📸",
        "profile_pic": "https://images.unsplash.com/photo-1463453091185-61582044d556?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "ishaan_gupta",
        "first_name": "Ishaan",
        "last_name": "Gupta",
        "email": "ishaan.gupta@campus.edu",
        "program": "Computer Science",
        "semester": 2,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Freshman surviving 8am calculus and learning full-stack dev 🚀☕",
        "profile_pic": "https://images.unsplash.com/photo-1501196354995-cbb51c65aaea?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "olivia_brown",
        "first_name": "Olivia",
        "last_name": "Brown",
        "email": "olivia.brown@campus.edu",
        "program": "Law & Public Policy",
        "semester": 6,
        "gender": "F",
        "relationship_status": "taken",
        "bio": "Moot court finalist ⚖️ | Model UN chief delegate | Coffee powered ☕",
        "profile_pic": "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "arjun_nair",
        "first_name": "Arjun",
        "last_name": "Nair",
        "email": "arjun.nair@campus.edu",
        "program": "Mathematics",
        "semester": 4,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Pure math & chess enthusiast ♟️📐 | Resident campus puzzle solver",
        "profile_pic": "https://images.unsplash.com/photo-1520409364224-63400afe26e5?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "riya_sharma",
        "first_name": "Riya",
        "last_name": "Sharma",
        "email": "riya.sharma@campus.edu",
        "program": "Computer Science",
        "semester": 4,
        "gender": "F",
        "relationship_status": "single",
        "bio": "Tech mentor & hackathon enthusiast 💻 | Open-source contributor ✨",
        "profile_pic": "https://images.unsplash.com/photo-1548142813-c348350df52b?w=400&auto=format&fit=crop&q=80",
    },
    {
        "username": "aman_patel",
        "first_name": "Aman",
        "last_name": "Patel",
        "email": "aman.patel@campus.edu",
        "program": "Robotics & AI",
        "semester": 6,
        "gender": "M",
        "relationship_status": "single",
        "bio": "Autonomous drones & robotic vision 🛸 | Hardware lab regular",
        "profile_pic": "https://images.unsplash.com/photo-1513956589380-bad6acb9b9d4?w=400&auto=format&fit=crop&q=80",
    },
]

profiles_list = []
for s in STUDENTS_DATA:
    user, created = User.objects.get_or_create(
        username=s["username"],
        defaults={"email": s["email"], "first_name": s["first_name"], "last_name": s["last_name"]}
    )
    user.set_password("1234")
    user.first_name = s["first_name"]
    user.last_name = s["last_name"]
    user.email = s["email"]
    user.save()

    prof, p_created = Profile.objects.get_or_create(
        username=user,
        defaults={
            "f_name": s["first_name"],
            "l_name": s["last_name"],
            "program": s["program"],
            "semester": s["semester"],
            "gender": s["gender"],
            "relationship_status": s["relationship_status"],
            "bio": s["bio"],
            "profile_pic": s["profile_pic"],
        }
    )
    if not p_created:
        prof.f_name = s["first_name"]
        prof.l_name = s["last_name"]
        prof.program = s["program"]
        prof.semester = s["semester"]
        prof.gender = s["gender"]
        prof.relationship_status = s["relationship_status"]
        prof.bio = s["bio"]
        prof.profile_pic = s["profile_pic"]
        prof.save()

    profiles_list.append(prof)

# Also include existing user profiles (atharv, codespace, rzrtrox, etc.)
all_campus_profiles = list(Profile.objects.all())
print(f"Total student profiles in system: {len(all_campus_profiles)}")

# ==========================================
# 2. MUTUAL FOLLOWS & FOLLOWING
# ==========================================
print("Creating realistic campus follow relationships...")
for p1 in all_campus_profiles:
    # Each student follows 6 to 14 random classmates
    follow_targets = random.sample([p for p in all_campus_profiles if p.id != p1.id], k=min(10, len(all_campus_profiles) - 1))
    for p2 in follow_targets:
        Follow.objects.get_or_create(follower=p1, following=p2, defaults={"status": "accepted"})

print(f"Total follows count: {Follow.objects.count()}")

# ==========================================
# 3. REALISTIC POSTS (6 TO 9 PER USER)
# ==========================================
print("Seeding realistic university posts & comments...")

# High-quality sample lightweight videos
SAMPLE_VIDEOS = [
    "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4",
    "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerEscapes.mp4",
    "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4",
    "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerJoyBlazes.mp4",
    "https://www.w3schools.com/html/mov_bbb.mp4",
]

# Post templates tailored for college life
POST_TEMPLATES = [
    {
        "category": "campus_life",
        "caption": "Golden hour at the central library quad. Nothing beats this campus vibe right before midterms 📚✨",
        "image": "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "achievement",
        "caption": "Beyond thrilled to announce that our team took 1st Place at the Inter-College Hackathon! 🏆 36 hours of non-stop coding, energy drinks, and zero sleep paid off. Proud of everyone involved! 🚀",
        "image": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "event",
        "caption": "Annual Cultural Fest Day 1 was electric! Incredible live performances at the amphitheater 🔥 Check out the energy!",
        "image": None,
        "video": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4",
    },
    {
        "category": "question",
        "caption": "Does anyone have professor Sharma's lecture slides for Operating Systems Chapter 4? Was sick on Tuesday and missed the memory management lecture! 🙏",
        "image": None,
        "video": None,
    },
    {
        "category": "campus_life",
        "caption": "Late night study session at the student union cafe. That matcha iced latte is saving my GPA right now ☕🍵",
        "image": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "lost_found",
        "caption": "LOST & FOUND: Found a blue Hydro Flask with sticker decals in Seminar Hall B row 4. Handed it over to the security desk on ground floor!",
        "image": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "achievement",
        "caption": "Officially finished defending my Capstone project design! Massive thanks to my lab partner and advisor for the guidance over the last 8 months 🎓🙌",
        "image": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "event",
        "caption": "Intramural Basketball Tournament Semi-Finals recap! Defense was insane in the 4th quarter 🏀 Next stop: Finals this Saturday!",
        "image": None,
        "video": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4",
    },
    {
        "category": "help",
        "caption": "Looking for 1 more roommate for a 3BHK flat near North Campus gate (5 min walk). Rent is super reasonable and fully furnished. DM me if interested! 🏠",
        "image": None,
        "video": None,
    },
    {
        "category": "campus_life",
        "caption": "Campus fountain area looking peaceful during morning mist. Definitely making 8 AM classes slightly more tolerable 🌿☀️",
        "image": "https://images.unsplash.com/photo-1519452635265-7b1fbfd1e4e0?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "achievement",
        "caption": "Paper accepted at the National Student Research Conference! Can't wait to present our findings on sustainable campus micro-grids next month 🔬📊",
        "image": "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "campus_life",
        "caption": "Robotics team running autonomous obstacle navigation trials in the robotics arena. Check out the rover in action 🤖🛠️",
        "image": None,
        "video": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerEscapes.mp4",
    },
    {
        "category": "general",
        "caption": "Reminder: Campus blood donation drive is tomorrow from 10 AM to 4 PM at the Medical Centre. Please consider stopping by if you can donate! ❤️🩸",
        "image": None,
        "video": None,
    },
    {
        "category": "campus_life",
        "caption": "Weekend pottery and design workshop at the fine arts pavilion. Pure therapy away from all the code and assignments 🎨🏺",
        "image": "https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
    {
        "category": "question",
        "caption": "Anyone know if the campus gym is open during Sunday evening hours this semester? Schedule board has two conflicting timings posted.",
        "image": None,
        "video": None,
    },
    {
        "category": "event",
        "caption": "Astronomy night with the Aerospace Society! Clearest night sky of the season. Jupiter and 3 of its moons were crystal clear through the telescope 🔭🌌",
        "image": "https://images.unsplash.com/photo-1506703719100-a0f3a48c0f86?w=1080&auto=format&fit=crop&q=80",
        "video": None,
    },
]

REALISTIC_COMMENTS = [
    "Bro this is incredible! Huge congratulations! 🔥🔥",
    "Sending you the notes right now, check your DMs!",
    "Library 3rd floor AC has been down all week honestly 😭",
    "So well deserved!! Proud of you!",
    "Count me in for the match this weekend 🏀",
    "Where did you get that coffee from? Looks so aesthetic",
    "The 8 AM struggle is real every single day lmao",
    "Such an awesome shot! What camera lens did you use?",
    "Let's go team!! Super proud of this project 🚀",
    "Shared this with my floor group chat!",
    "Can vouch for this, best study spot on campus hands down",
    "See you at the student union later!",
    "That rover run was so smooth in person 🔥",
    "Amazing work as always! Keep inspiring us",
]

REALISTIC_REPLIES = [
    "Thanks so much!! Appreciate it 🙏",
    "Got them, you're an absolute lifesaver! 🙌",
    "Haha right?? It's like a sauna up there",
    "Shot it on my 35mm f/1.8 lens! 📸",
    "Catch you at 5 PM near the court!",
    "Student center ground floor right next to the bookstore!",
]

total_posts_created = 0
for prof in all_campus_profiles:
    # Give each student between 5 and 8 realistic posts
    num_posts = random.randint(5, 8)
    chosen_templates = random.sample(POST_TEMPLATES, k=min(num_posts, len(POST_TEMPLATES)))

    for tmpl in chosen_templates:
        # Vary creation time across the last 14 days
        hours_ago = random.randint(1, 300)
        post_time = timezone.now() - timedelta(hours=hours_ago)

        post = Post.objects.create(
            profile=prof,
            caption=tmpl["caption"],
            category=tmpl["category"],
            image=tmpl["image"],
            video=tmpl["video"],
        )
        # Update auto_now_add timestamps manually
        Post.objects.filter(id=post.id).update(created_at=post_time, updated_at=post_time)
        total_posts_created += 1

        # Add random likes from other classmates
        other_students = [p for p in all_campus_profiles if p.id != prof.id]
        liked_by = random.sample(other_students, k=random.randint(3, min(14, len(other_students))))
        post.likes.add(*liked_by)

        # Add 2 to 5 realistic comments
        commenters = random.sample(other_students, k=random.randint(2, min(5, len(other_students))))
        for c_author in commenters:
            c_text = random.choice(REALISTIC_COMMENTS)
            c_time = post_time + timedelta(minutes=random.randint(5, 180))

            comment = Comment.objects.create(
                post=post,
                author=c_author,
                content=c_text,
            )
            Comment.objects.filter(id=comment.id).update(created_at=c_time)

            # Add likes on comment
            c_likers = random.sample(other_students, k=random.randint(0, min(5, len(other_students))))
            comment.likes.add(*c_likers)

            # 40% chance of a threaded reply
            if random.random() < 0.45:
                reply_author = prof if random.random() < 0.7 else random.choice(other_students)
                r_text = random.choice(REALISTIC_REPLIES)
                r_time = c_time + timedelta(minutes=random.randint(4, 60))

                reply = Comment.objects.create(
                    post=post,
                    author=reply_author,
                    parent=comment,
                    content=r_text,
                )
                Comment.objects.filter(id=reply.id).update(created_at=r_time)

print(f"Total posts created: {total_posts_created}")
print(f"Total comments created: {Comment.objects.count()}")

# ==========================================
# 4. ACTIVE STORIES FOR 10 PROFILES (LAST 24 HOURS)
# ==========================================
print("Seeding active 24h stories across 10 student profiles...")

# Clean existing stories to have fresh active 24h stories
Story.objects.all().delete()

STORIES_DATA_BLUEPRINT = [
    {
        "username": "aarav_mehta",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Coffee + React native debugging session ☕💻",
            },
            {
                "image": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Hackathon team registered for next weekend! Let's build 🚀",
            },
        ],
    },
    {
        "username": "ananya_iyer",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Data science lab visualization finally working 📊✨",
            },
            {
                "image": None,
                "video": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4",
                "caption": "Campus band playing live right now by the quad! 🎶🔥",
            },
            {
                "image": "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Sunset walk across campus 🌇",
            },
        ],
    },
    {
        "username": "zack_miller",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1581092160607-ee22621dd758?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Formula Student chassis welding completed today 🏎️🛠️",
            },
            {
                "image": None,
                "video": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerEscapes.mp4",
                "caption": "Engine test run on the dyno! Sound on 🔊🔥",
            },
        ],
    },
    {
        "username": "priya_patel",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "PCR thermal cycler running late into the evening 🧬🧪",
            },
            {
                "image": "https://images.unsplash.com/photo-1519452635265-7b1fbfd1e4e0?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Beautiful morning on the way to bio lecture 🌿",
            },
        ],
    },
    {
        "username": "lucas_silva",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Scale model architectural draft progress 🏛️📐",
            },
            {
                "image": "https://images.unsplash.com/photo-1517841905240-472988babdf9?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Critique session survived! Time for food 🌮",
            },
        ],
    },
    {
        "username": "maya_chen",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Cognitive psychology readings done for the week 📚☕",
            },
            {
                "image": None,
                "video": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4",
                "caption": "Campus carnival fun! 🎡🎉",
            },
        ],
    },
    {
        "username": "rohan_verma",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Training the computer vision classifier on RTX GPU 🤖⚡",
            },
            {
                "image": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Team meeting in the innovation sandbox 🚀",
            },
        ],
    },
    {
        "username": "chloe_adams",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1499750310107-5fef28a66643?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Editing the front page for tomorrow's issue 📰✍️",
            },
            {
                "image": "https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Guest speaker session starting soon at main hall! 🎤",
            },
        ],
    },
    {
        "username": "leo_martinez",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1546519638-68e109498ffc?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Pre-game warmups at the arena 🏀🔥",
            },
            {
                "image": None,
                "video": "https://www.w3schools.com/html/mov_bbb.mp4",
                "caption": "Winning buzzer beater highlight! 🏆🎉",
            },
        ],
    },
    {
        "username": "emily_watson",
        "slides": [
            {
                "image": "https://images.unsplash.com/photo-1581291518857-4e27b48ff24e?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "New campus mobile app redesign mockup in Figma 📱✨",
            },
            {
                "image": "https://images.unsplash.com/photo-1460518451285-97b6aa326961?w=1080&auto=format&fit=crop&q=80",
                "video": None,
                "caption": "Art studio color palette experiments 🎨",
            },
        ],
    },
]

total_stories_created = 0
for s_data in STORIES_DATA_BLUEPRINT:
    author_prof = Profile.objects.filter(username__username=s_data["username"]).first()
    if not author_prof:
        continue

    for slide in s_data["slides"]:
        # Created within the last 18 hours so they are definitely active
        hours_ago = random.uniform(1.0, 18.0)
        story_time = timezone.now() - timedelta(hours=hours_ago)

        story = Story.objects.create(
            profile=author_prof,
            image=slide["image"],
            video=slide["video"],
            caption=slide["caption"],
        )
        Story.objects.filter(id=story.id).update(created_at=story_time)
        total_stories_created += 1

        # Add 3 to 8 viewers
        potential_viewers = [p for p in all_campus_profiles if p.id != author_prof.id]
        viewers = random.sample(potential_viewers, k=random.randint(3, min(8, len(potential_viewers))))
        story.viewers.add(*viewers)

        # Add 1 to 4 likes
        likers = random.sample(viewers, k=random.randint(1, min(4, len(viewers))))
        story.likes.add(*likers)

print(f"Total active stories created: {total_stories_created} across {len(STORIES_DATA_BLUEPRINT)} student authors!")

# ==========================================
# 5. GENERATE CREDENTIALS FILE
# ==========================================
cred_filepath = Path("STUDENT_CREDENTIALS.md")
with open(cred_filepath, "w", encoding="utf-8") as f:
    f.write("# CampusConnect - University Student Database Credentials\n\n")
    f.write("All student accounts in this realistic database share the same password for convenience:\n")
    f.write("**Universal Password**: `1234`\n\n")
    f.write("| Full Name | Username | Password | Program & Semester | Gender | Relationship | Total Posts |\n")
    f.write("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n")
    for prof in all_campus_profiles:
        name = f"{prof.f_name or ''} {prof.l_name or ''}".strip() or prof.username.username
        posts_cnt = prof.posts.count()
        f.write(f"| **{name}** | `{prof.username.username}` | `1234` | {prof.program} (Sem {prof.semester}) | {prof.get_gender_display()} | {prof.get_relationship_status_display()} | {posts_cnt} posts |\n")
    f.write("\n\n---\n")
    f.write("### How to test:\n")
    f.write("1. Go to the login page: `http://localhost:8000/login`\n")
    f.write("2. Login using any username above (e.g. `aarav_mehta`, `ananya_iyer`, `priya_patel`, or your personal account) with password `1234`.\n")
    f.write("3. You will immediately see the lively campus feed, stories rail with multi-slide student stories, mutual comments, likes, and follow networks!\n")

print(f"Wrote credentials table to {cred_filepath.name}")
print("University Database Seeding Completed Successfully!")
