from collections import defaultdict

users_db: dict[str, dict] = {}          # username -> {hashed_password, user_id}
sessions_db: dict[str, dict] = {}       # token -> {username, created_at, requests}
rate_limit_store: dict[str, list] = defaultdict(list)  # key -> [timestamps]