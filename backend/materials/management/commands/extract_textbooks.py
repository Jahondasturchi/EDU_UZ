from django.core.management.base import BaseCommand

from catalog.models import Textbook
from materials.models import TextbookText


class Command(BaseCommand):
    help = "Extract plain text from uploaded PDF textbooks so AI prompts can quote them."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true")

    def handle(self, *args, force, **options):
        from pypdf import PdfReader

        books = Textbook.objects.all()
        if not force:
            books = books.filter(extracted__isnull=True)
        for book in books:
            if not book.file.name.lower().endswith(".pdf"):
                self.stderr.write(f"SKIPPED (not a PDF): {book}")
                continue
            try:
                with book.file.open("rb") as handle:
                    pages = [page.extract_text() or "" for page in PdfReader(handle).pages]
            except Exception as exc:  # damaged or encrypted file
                self.stderr.write(self.style.ERROR(f"FAILED {book}: {exc!r}"))
                continue
            text = "\n".join(pages)
            TextbookText.objects.update_or_create(textbook=book, defaults={"text": text})
            note = "" if len(text) > 5000 else "  (matn deyarli yo‘q: skanerlangan PDF bo‘lishi mumkin)"
            self.stdout.write(f"{book}: {len(text)} belgi{note}")
