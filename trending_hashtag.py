from datetime import datetime, timedelta
from collections import Counter
import re

# Store posts with timestamps
posts = []

while True:

    print("\n--- TRENDING HASHTAG DETECTION ---")
    print("1. Add New Post")
    print("2. Display Top 5 Trending Hashtags")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        post = input("Enter your social media post: ")

        # Get current timestamp
        current_time = datetime.now()

        # Extract hashtags
        hashtags = re.findall(r"#\w+", post.lower())

        if hashtags:
            posts.append((current_time, hashtags))
            print("Post added successfully!")
        else:
            print("No hashtags found in the post!")

    elif choice == "2":

        # Current time
        current_time = datetime.now()

        # Calculate last 60 minutes
        time_limit = current_time - timedelta(minutes=60)

        # Remove expired posts
        posts = [
            (timestamp, hashtags)
            for timestamp, hashtags in posts
            if timestamp >= time_limit
        ]

        # Count hashtags
        hashtag_count = Counter()

        for timestamp, hashtags in posts:
            hashtag_count.update(hashtags)

        # Display top 5 hashtags
        print("\n--- TOP 5 TRENDING HASHTAGS ---")

        if hashtag_count:
            top_five = hashtag_count.most_common(5)

            for hashtag, count in top_five:
                print(hashtag, ":", count, "posts")
        else:
            print("No trending hashtags available!")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")