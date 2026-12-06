from dataclasses import dataclass, field


@dataclass
class ClubMember:
    member_id: str
    name: str
    pronouns: str = ""
    role: str = "Member"


@dataclass
class ClubPost:
    title: str
    details: str
    date_time: str = ""
    room: str = ""
    notify_members: bool = True
    attachment: str = ""


@dataclass
class MediaAsset:
    asset_id: str
    filename: str
    uploaded_label: str = "Uploaded just now"
    kind: str = "photo"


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
    members: int = 1
    joined: bool = False
    member_list: list[ClubMember] = field(default_factory=list)
    posts: list[ClubPost] = field(default_factory=list)
    assets: list[MediaAsset] = field(default_factory=list)


CLUBS: list[Club] = [
    Club("robotics", "Robotics Club", "Academic", "Sample room 101", "Build and test robots together.", members=48),
    Club("photography", "Photography Club", "Arts", "Sample room 204", "Photo walks and editing nights.", members=32),
    Club("board_games", "Board Games Club", "Games", "Sample room 310", "Weekly drop-in game evenings.", members=64),
    Club("hiking", "Hiking Club", "Sports", "Sample room 115", "Day trips for all levels.", members=51),
    Club("film_society", "Film Society", "Arts", "Sample room 222", "Screenings and discussion.", members=27),
    Club("cooking", "Cooking Club", "Culture", "Sample room 008", "Learn and share recipes.", members=39),
]

CATEGORIES = ["All", "Academic", "Arts", "Culture", "Games", "Sports"]