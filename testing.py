from pathlib import Path

from pn_yt2slides import download_video


def main():
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    downloads_dir = Path("downloads")

    print(f"Starting download for: {url}")
    video_path = download_video(url, downloads_dir)
    if not video_path:
        print("Video download failed. Exiting.")
        return

    print(f"Video downloaded to: {video_path}")


if __name__ == "__main__":
    main()