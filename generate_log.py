import requests
from lib.generate_log import generate_log


def fetch_data():
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException:
        print("Could not fetch data from the API.")
        return None


def main():
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title"))

        log_data = [
            f"Post ID: {post.get('id')}",
            f"Title: {post.get('title')}",
            f"Body: {post.get('body')}"
        ]

    else:
        log_data = ["API data could not be retrieved."]

    generate_log(log_data)


if __name__ == "__main__":
    main()