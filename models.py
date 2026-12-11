from dataclasses import dataclass, field
from tkinter import messagebox
import os

from pyexpat.errors import messages

ALLOWED_MEDIA_EXTENSIONS = {
    ".png",
    ".gif",
    ".jpg",
    ".jpeg",
    ".mp4",
    ".mov",
    ".pdf",
}
MAX_MEDIA_SIZE_KB = 10240  # 10 MB





@dataclass
class Student:
    student_number: int
    name: str
    verified: bool = False

    def verify_id(self) -> bool:
        self.verified = self.student_number > 0
        return self.verified


@dataclass
class ClubPost:
    title: str
    details: str
    date_time: str = ""
    room: str = ""
    attachment: str = ""
    file_path: str = ""

@dataclass
class MediaAsset:
    asset_id: str
    filename: str
    uploaded_label: str = "Uploaded just now"
    kind: str = "photo"
    file_path: str = ""
    size_kb: float = 0.0

@dataclass
class Notification:
    title: str
    club: str

@dataclass
class ClubMember:
    member_id: str
    name: str
    club_name: str
    notification_list: list[Notification]
    pronouns: str = ""
    role: str = "Member"
    join_date: str = "2026-09-01"

    def receive_notif(self, post: ClubPost):
        new_notification = Notification(post.title, self.club_name)
        self.notification_list.insert(0,new_notification)
        #print(f"notif list len: {len(self.notification_list)}")


@dataclass
class ClubExecutive(ClubMember):
    role: str = "Executive"


@dataclass
class Club:
    club_id: str
    name: str
    category: str
    room: str
    description: str = ""
    contact_link: str = ""
    photo_path: str = ""
    creator_id: str = ""
    building_name: str = ""
    room_number: str = ""
    members: int = 1
    joined: bool = False
    member_list: list[ClubMember] = field(default_factory=list)
    posts: list[ClubPost] = field(default_factory=list)
    assets: list[MediaAsset] = field(default_factory=list)

    @property
    def club_name(self) -> str:
        return self.name

    @club_name.setter
    def club_name(self, value: str):
        self.name = value

    def change_room(self, building_name: str, room_number: str, room_label: str = ""):
        self.building_name = building_name
        self.room_number = room_number
        if room_label:
            self.room = room_label
        else:
            self.room = f"{building_name} {room_number}".strip()

    def notify_members(self, clubpost: ClubPost):
        for member in self.member_list:
            member.receive_notif(clubpost)

    def remove_member_by_name(self, username: str):
        self.member_list = [m for m in self.member_list if m.name != username]


@dataclass
class StudentProfile:
    student_number: int
    username: str
    password: str
    pass_hint: str
    memberships: list[ClubMember]
    bio: str = ""

    def add_membership(self, membershipID):
        self.memberships.append(membershipID)
        
    def remove_membership_by_club(self, club_name: str):
        self.memberships = [m for m in self.memberships if m.club_name != club_name]

    #def get_notifs(self):
    #    self.notifications.clear()
    #    for club in self.memberships:
    #        for post in club.posts:
    #            self.notifications.insert(0, post)

    def change_password(self, new_password: str) -> bool:
        if len(new_password) >= 4:
            self.password = new_password
            return True
        else:
            messagebox.showerror(
                "Error",
                "password must be longer than 4 characters.",
                )
        return False


def validate_media_asset(file_path: str):
    # Returns (is_valid, message, size_kb, kind) for a selected file.
    # reject invalid paths (empty or file does not exist on disk)
    if not file_path or not os.path.exists(file_path):
        return False, "Selected file does not exist.", 0.0, "unknown"

    # get the file path and change to lowercase to check if its a valid file type
    ext = os.path.splitext(file_path)[1].lower()
    if ext not in ALLOWED_MEDIA_EXTENSIONS:
        allowed = ", ".join(sorted(ALLOWED_MEDIA_EXTENSIONS)) #list allowed files alphabetically
        return False, f"Unsupported file format '{ext}'. Allowed: {allowed}", 0.0, "unknown"

    size_kb = round(os.path.getsize(file_path) / 1024, 1)
    if size_kb > MAX_MEDIA_SIZE_KB:
        return False, f"File exceeds {MAX_MEDIA_SIZE_KB} KB (10 MB) limit.", size_kb, "unknown"

    if ext in {".png", ".gif", ".jpg", ".jpeg"}:
        kind = "photo"
    elif ext in {".mp4", ".mov"}:
        kind = "video"
    else:
        kind = "document"

    return True, "Media asset is valid.", size_kb, kind
    return True, "Media asset is valid.", size_kb, kind


CLUBS: list[Club] = [
    Club("robotics", "Robotics Club", "Academic", "Sample room 101", "Build and test robots together.", members=48),
    Club("photography", "Photography Club", "Arts", "Sample room 204", "Photo walks and editing nights.", members=32),
    Club("board_games", "Board Games Club", "Games", "Sample room 310", "Weekly drop-in game evenings.", members=64),
    Club("hiking", "Hiking Club", "Sports", "Sample room 115", "Day trips for all levels.", members=51),
    Club("film_society", "Film Society", "Arts", "Sample room 222", "Screenings and discussion.", members=27),
    Club("cooking", "Cooking Club", "Culture", "Sample room 008", "Learn and share recipes.", members=39),
]

CATEGORIES = ["All", "Academic", "Arts", "Culture", "Games", "Sports"]

#current user
Current_User = StudentProfile(101010, "John doe", "snake","favorite_animal",[],"hi im john")
