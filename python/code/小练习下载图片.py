import requests
import time

def download_image(url):
    response = requests.get(url)
    with open(str(time.time())+'.jpg', 'wb') as f:
        f.write(response.content)
        print(f"已下载: {str(time.time())+'.jpg'}")

def main():
    imgs =['https://picsum.photos/seed/landscape/800/600.jpg?utm_source=chatgpt.com','https://picsum.photos/seed/city/800/600.jpg?utm_source=chatgpt.com','https://picsum.photos/seed/nature/800/600.jpg?utm_source=chatgpt.com']
    for img in imgs:
        download_image(img)

if __name__ == "__main__":
    main()