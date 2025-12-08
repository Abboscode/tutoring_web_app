
def chunk_generator(file_path: str, start: int, end: int, chunk_size: int = 1024 * 1024):
    with open(file_path, "rb") as video:
        video.seek(start)
        remaining = end - start + 1
        while remaining > 0:
            bytes_to_read = min(chunk_size, remaining)
            data = video.read(bytes_to_read)
            if not data:
                break
            remaining -= len(data)
            yield data