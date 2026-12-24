from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from catalog.importer import PlanImportError, import_plan_file


class Command(BaseCommand):
    help = "Import every yearly plan (.xlsx/.xls) found under the given folders."

    def add_arguments(self, parser):
        parser.add_argument("folders", nargs="+", type=Path)

    def handle(self, *args, folders, **options):
        files = []
        for folder in folders:
            if not folder.is_dir():
                raise CommandError(f"Not a folder: {folder}")
            files += sorted(p for p in folder.rglob("*") if p.suffix.lower() in (".xlsx", ".xls"))
        done = lessons = 0
        for path in files:
            try:
                plan, count = import_plan_file(path.read_bytes(), path.name)
            except PlanImportError as exc:
                self.stderr.write(self.style.WARNING(f"SKIPPED {path.name}: {exc}"))
                continue
            except Exception as exc:  # a damaged workbook must not stop the whole run
                self.stderr.write(self.style.ERROR(f"FAILED {path.name}: {exc!r}"))
                continue
            done += 1
            lessons += count
            if count < 30:
                self.stderr.write(self.style.WARNING(f"SHORT ({count} lessons) {path.name}"))
        self.stdout.write(self.style.SUCCESS(f"{done}/{len(files)} plans, {lessons} lessons"))
