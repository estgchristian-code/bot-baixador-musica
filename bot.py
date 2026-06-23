import yt_dlp

ydl_opts = {
    'format': 'bestaudio/best',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

link = input("Cole o link do video do Youtube aqui: ")

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([link])

print("Download concluído com sucesso!")