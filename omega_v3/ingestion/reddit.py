import praw

def get_reddit_trends(client_id, client_secret, user_agent):
    reddit = praw.Reddit(
        client_id=client_id,
        client_secret=client_secret,
        user_agent=user_agent
    )

    posts = []

    for post in reddit.subreddit("all").hot(limit=10):
        posts.append({
            "title": post.title,
            "text": post.selftext,
            "score": post.score
        })

    return posts
