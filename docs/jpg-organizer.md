# JPG organizer

[Back to the launch commands](../README.md#run-one-exercise)

The filename for this exercise is `import os.py`. It moves photos into a destination folder while keeping their filenames.

> [!CAUTION]
> Test with copies in a separate folder. The program starts moving files immediately after the second prompt. There is no preview or undo step.

For a first run, create a folder called `PhotoTrial` and put a few disposable copies inside it. Keep the originals elsewhere.

<!-- Pressing Enter accepts the default for each folder prompt. -->

<!-- The source check tests whether the path exists, rather than whether it is a directory; supplying the path of an existing regular file is not a valid scan. -->

<!-- An absolute destination input can override the source prefix when joined by os.path.join; keep examples relative to the disposable source directory. -->

## Answer the two folder prompts

| Prompt | Example answer | What Enter alone does |
| --- | --- | --- |
| Source folder | `C:\Photos\PhotoTrial` | Uses the terminal’s current folder |
| Destination folder name | `Selected` | Uses `Organized_JPGs` inside the source |

On macOS or Linux, an absolute source path might look like `/home/sam/PhotoTrial`. Enter the path without surrounding quotes at the program prompt, even if it contains spaces. Use a simple folder name for the destination to keep it inside the source.

<!-- The terminal parses the launch command. The Python input prompts read quote characters literally. -->

<!-- The filename extension is checked without regard to letter case. -->

<!-- The filter relies on a filename suffix, so a disposable text file renamed with a JPG extension is also selected; it is not evidence of image validity. -->

## Which files move?

| Example in the source folder | Result |
| --- | --- |
| `portrait.jpg`, `GROUP.JPEG`, `street.JpG` | Moved |
| `chart.png`, `scan.webp`, `photo.jpg.txt` | Left in place |
| `album/portrait.jpg` | Left in its subfolder |
| A folder named `archive.jpg` | Left in place |

The organizer checks the end of each filename. It does not inspect image contents or convert file formats.

<!-- Inspect the destination for matching filenames before moving photos. -->

<!-- A symbolic link to a regular file can satisfy os.path.isfile; use ordinary disposable photo copies when testing predictable move behavior. -->

## Check the destination first

Use an empty destination with a different name from the source. If both folders contain `photo.jpg`, the move can overwrite the existing file or raise an error, depending on the system.

To keep both photos, rename one copy before starting. If the source is missing, the program prints an error. If a move fails partway through, inspect both folders before trying again.

## A small practice run

Place copies named `blue.jpg`, `green.JPEG` and `red.png` in `PhotoTrial`. Choose that folder as the source and press Enter at the destination prompt.

| Location after the run | Expected contents |
| --- | --- |
| `PhotoTrial` | `red.png` and the new folder |
| `PhotoTrial/Organized_JPGs` | `blue.jpg` and `green.JPEG` |

The final count should be **2**. Open the destination and check both copies before using the organizer on a larger set.

<!-- For a repeatability test, add one new eligible file after the first run and verify the second run reports one rather than recounting the existing destination files. -->

## Run again or restore the practice folder

With the same source and no new files, the next run should report **0** moves. The JPGs are already inside a subfolder, outside the scan.

To restore the practice layout, compare filenames in the two folders first, then move only the two practice photos back. If an existing filename conflicts, keep both versions under different names until you have checked them.

<!-- For manual checks, use a separate empty destination and copies of the source photos. The organizer moves files and has no undo prompt. -->

<!-- The scan lists only the source directory. A JPG inside a subfolder is outside the scan unless that subfolder is selected as the source. -->

<!-- The source prompt defaults to the working directory, which may differ from the script directory. -->

<!-- The destination prompt joins the supplied name to the source path. Use a simple relative name in examples. -->

<!-- The organizer checks whether the source exists before creating the destination directory. -->

<!-- The destination directory is created with exist_ok enabled. An existing directory is reused. -->

<!-- The scan uses os.listdir on the source directory and checks each entry with os.path.isfile. -->

<!-- Extension matching lowercases the filename for comparison and preserves the original filename when moving. -->

<!-- The move count increases after shutil.move returns. A failed move may leave a partial result. -->

<!-- The completion message says .jpg files even though the filter also accepts .jpeg. -->

<!-- For a practice run, include an unrelated extension to demonstrate that the filter leaves it in place. -->

<!-- Avoid selecting the source folder itself as the destination when testing file conflicts. -->
