import os


def ensure_upload_folder(path):
    if path and not os.path.exists(path):
        os.makedirs(path, exist_ok=True)