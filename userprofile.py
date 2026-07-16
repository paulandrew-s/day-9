from typing import List, Optional, TypedDict

class UserProfile(TypedDict):
    id: int
    name: str
    email: str
    bio: Optional[str]


def format_user_profile(users:List[UserProfile]) -> List:
    return ["{}({})".format(u['name'], u['email']) for u in users]

users = [
    {
        'id':1
    }
]