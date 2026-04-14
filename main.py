import argparse
import asyncio
import logging
import shutil
from pathlib import Path


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

semaphore = asyncio.Semaphore(10)
stats = {"files": 0}


def get_unique_path(path: Path) -> Path:
    counter = 1
    new_path = path

    while new_path.exists():
        new_path = path.with_stem(f"{path.stem}_{counter}")
        counter += 1

    return new_path


async def copy_file(file_path: Path, output_folder: Path) -> None:
    async with semaphore:
        try:
            extension = file_path.suffix[1:].lower() if file_path.suffix else "no_extension"
            target_folder = output_folder / extension
            target_folder.mkdir(parents=True, exist_ok=True)

            target_file = get_unique_path(target_folder / file_path.name)

            await asyncio.to_thread(shutil.copy2, file_path, target_file)

            stats["files"] += 1
            logging.info("Copied file: %s -> %s", file_path, target_file)
        except Exception as error:
            logging.error("Error copying file %s: %s", file_path, error)


async def read_folder(source_folder: Path, output_folder: Path) -> None:
    tasks = []

    try:
        for item in source_folder.iterdir():
            if item.is_dir():
                tasks.append(read_folder(item, output_folder))
            elif item.is_file():
                tasks.append(copy_file(item, output_folder))
    except Exception as error:
        logging.error("Error reading folder %s: %s", source_folder, error)

    if tasks:
        await asyncio.gather(*tasks)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Asynchronously sort files by extension"
    )
    parser.add_argument("source", help="Path to source folder")
    parser.add_argument("output", help="Path to output folder")
    return parser.parse_args()


async def main():
    args = parse_args()

    source_folder = Path(args.source)
    output_folder = Path(args.output)

    if not source_folder.exists() or not source_folder.is_dir():
        logging.error("Source folder does not exist or is not a directory: %s", source_folder)
        return

    output_folder.mkdir(parents=True, exist_ok=True)

    await read_folder(source_folder, output_folder)

    print(f"Processed files: {stats['files']}")


if __name__ == "__main__":
    asyncio.run(main())