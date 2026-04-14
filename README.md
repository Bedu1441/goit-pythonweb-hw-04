# GoIT Python Web HW-04

Asynchronous file sorter that organizes files by extension.

---

## Features

- Recursive folder scanning
- Asynchronous file processing (asyncio)
- File sorting by extension
- Automatic folder creation
- Error logging

---

## Usage

```bash
python main.py <source_folder> <output_folder>
```

## Result

Files are sorted into folders:

output/
├── txt/
├── jpg/
├── pdf/
├── png/
├── py/

## Technologies

Python 3
asyncio
pathlib
shutil
logging

## Improvements

Limited concurrency using `asyncio.Semaphore` to handle large numbers of files safely  
Prevented file overwriting by generating unique filenames  
Added basic processing statistics and logging for better visibility
