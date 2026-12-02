import subprocess
## na entrada coloque o nome e o formato do audio que quer converter.
## na saída coloque o nome e o formato .mp3.
entrada = "Tem que respeitar.mpeg"
saida = "Tem que respeitar.mp3"

subprocess.run([
    "ffmpeg",
    "-i", entrada,
    "-codec:a", "libmp3lame",
    "-b:a", "320k",
    saida
], check=True)

print("Conversão concluída!")