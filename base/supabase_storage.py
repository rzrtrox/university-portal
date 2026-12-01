import os
from pathlib import Path

from django.core.files.storage import Storage
from django.core.files.base import ContentFile
from dotenv import load_dotenv
from supabase import create_client

# Always locate and load .env from the project directory
_env_path = Path(__file__).resolve().parent.parent / ".env"
if _env_path.exists():
    load_dotenv(dotenv_path=_env_path)
else:
    load_dotenv()


class SupabaseStorage(Storage):

    def __init__(self):
        self.supabase = create_client(
            os.getenv("SUPABASE_URL"),
            os.getenv("SUPABASE_SERVICE_KEY"),
        )
        self.bucket = "media"

    def _save(self, name, content):
        file_data = content.read()

        # Upload / replace file
        self.supabase.storage.from_(self.bucket).upload(
            name,
            file_data,
            {
                "upsert": "true",
            }
        )

        return name

    def _open(self, name, mode="rb"):
        response = self.supabase.storage.from_(self.bucket).download(name)

        return ContentFile(response)

    def delete(self, name):
        self.supabase.storage.from_(self.bucket).remove([name])

    def exists(self, name):
        try:
            self.supabase.storage.from_(self.bucket).download(name)
            return True
        except Exception:
            return False

    def url(self, name):
        if str(name).startswith("http://") or str(name).startswith("https://"):
            return str(name)
        return (
            f"{os.getenv('SUPABASE_URL')}"
            f"/storage/v1/object/public/{self.bucket}/{name}"
        )