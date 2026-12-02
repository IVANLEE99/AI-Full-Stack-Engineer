import aiohttp
import asyncio
import time

async def download_image(sessions, url):
    print(f"开始下载: {url}")
    # 发送请求
    response = await sessions.get(url)
    # 读取响应内容
    content = await response.read()
    print('下载完毕')
    with open(str(time.time())+'.jpg', 'wb') as f:
        f.write(content)
        print(f"已下载: {str(time.time())+'.jpg'}")

async def main():
    # imgs =['https://picsum.photos/seed/landscape/800/600.jpg?utm_source=chatgpt.com','https://picsum.photos/seed/city/800/600.jpg?utm_source=chatgpt.com','https://picsum.photos/seed/nature/800/600.jpg?utm_source=chatgpt.com']
    imgs = ['https://n.sinaimg.cn/spider20260129/217/w600h417/20260129/3e26-917ee55a8a42b8626807c332c24981de.png',
            'https://n.sinaimg.cn/finance/transform/97/w630h267/20260129/97c4-b211cc51784830f09ee19e450475c93b.png',
            'https://n.sinaimg.cn/spider20260129/539/w1439h700/20260129/e09a-cc2ca319e00f701ccfca3ebc62aa8772.png']
    # 创建会话
    sessions = aiohttp.ClientSession()
    
    # 创建协程列表
    coroutinee_list = [ download_image(sessions, url) for url in imgs ]
    
    # 执行协程列表
    await asyncio.gather(*coroutinee_list)
    
    # 关闭会话
    await sessions.close()

if __name__ == "__main__":
    asyncio.run(main())