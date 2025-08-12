from pydantic import BaseModel
from typing import List

class Module(BaseModel):
    id: int
    title: str
    subtitle: str
    icon: str
    description: str
    color: str
    category: str = "student-support"
    features: List[str] = []
    isActive: bool = True

# Static module data based on the provided content
MODULES_DATA = [
    {
        "id": 1,
        "title": "FriendFinder",
        "subtitle": "The Gateway",
        "icon": "users",
        "description": "In the outer layer of the Chakravyuha, soldiers had to find allies to survive. In college, your first challenge is finding genuine friends — not just random names on your contact list, but people who truly match your vibe and values. FriendFinder matches students based on shared interests, personality, and preferred connection type — forging healthy, respectful, and lasting friendships.",
        "color": "from-indigo-600 to-purple-600",
        "features": ["Interest-based matching", "Personality compatibility", "Respectful connections", "Long-term friendships"]
    },
    {
        "id": 2,
        "title": "CodeTracker",
        "subtitle": "The Skill Monitor", 
        "icon": "code",
        "description": "Once inside, a warrior must keep track of their strength. For a student, coding skills are their armor. CodeTracker fetches live data from platforms like CodeChef and LeetCode, showing your progress, streaks, and strengths — so you know exactly where you stand and where to improve before the next battle.",
        "color": "from-blue-600 to-indigo-600",
        "features": ["Live platform integration", "Progress tracking", "Streak monitoring", "Skill assessment"]
    },
    {
        "id": 3,
        "title": "LearnSwap",
        "subtitle": "The Knowledge Trade",
        "icon": "repeat",
        "description": "In battle, warriors traded tactics to outsmart the enemy. In college, students can trade knowledge. LearnSwap connects you with peers so you can exchange skills — you teach one subject, they teach you another. Java for Maths, Python for Chemistry — everyone grows together, everyone wins.",
        "color": "from-purple-600 to-pink-600",
        "features": ["Skill exchange platform", "Peer-to-peer learning", "Subject trading", "Mutual growth"]
    },
    {
        "id": 4,
        "title": "MoodTunes+",
        "subtitle": "The Mind Healer",
        "icon": "heart",
        "description": "A tired warrior loses the battle — the same goes for stressed students. MoodTunes+ detects your mood through webcam analysis or manual input, logs it into a wellness database, and suggests playlists to match — upbeat tracks to lift your mood, focus beats to power through tasks, or calming tunes to help you breathe again.",
        "color": "from-pink-600 to-rose-600",
        "features": ["Mood detection", "Wellness tracking", "Personalized playlists", "Mental health support"]
    },
    {
        "id": 5,
        "title": "SmartSplit",
        "subtitle": "The Treasurer",
        "icon": "calculator",
        "description": "Wars need resources. Students need money management. SmartSplit scans bills with OCR, splits costs among friends, and uses a debt minimization algorithm so you settle with the fewest possible transactions — keeping both friendships and wallets intact.",
        "color": "from-emerald-600 to-teal-600",
        "features": ["OCR bill scanning", "Smart cost splitting", "Debt minimization", "Friendship preservation"]
    },
    {
        "id": 6,
        "title": "CodePractice",
        "subtitle": "The Training Ground",
        "icon": "target",
        "description": "A warrior trains daily; a coder solves problems daily. CodePractice delivers curated problem sets and quick links to platforms like Codeforces and LeetCode — saving time, sharpening your skills, and ensuring your blade is always battle-ready.",
        "color": "from-orange-600 to-red-600",
        "features": ["Curated problem sets", "Platform integration", "Skill sharpening", "Daily practice"]
    },
    {
        "id": 7,
        "title": "BrainPuzzles", 
        "subtitle": "The Mind Sharpening Arena",
        "icon": "puzzle",
        "description": "In the Chakravyuha, victory often went to the one who could think faster than the enemy. BrainPuzzles offers logical, mathematical, and interview-style puzzles with hints and step-by-step solutions. It tracks your progress, unlocks harder levels as you improve.",
        "color": "from-violet-600 to-purple-600",
        "features": ["Logic puzzles", "Math challenges", "Interview prep", "Progressive difficulty"]
    },
    {
        "id": 8,
        "title": "SmartResume",
        "subtitle": "The Victory Flag",
        "icon": "flag",
        "description": "When the battle is won, you display your flag. In placements, your resume is your flag. SmartResume builds a professional PDF resume from your LinkedIn data — complete with modern themes, clean fonts, and custom sections — ready to impress recruiters at first glance.",
        "color": "from-amber-600 to-yellow-600",
        "features": ["LinkedIn integration", "Professional templates", "Modern design", "Recruiter-ready"]
    }
]