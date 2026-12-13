# A tiny program with one job: hand the judges a single line.
# I kept the setup plain so the last image does the laughing work.
# The voice stays first-person, like a culprit explaining himself.
# Nothing else is printed, because extra words would blunt the sting.
# Revision pass: I trimmed the wording once more and guarded the output
# folder creation, so a rerun in a bare sandbox still lands cleanly.
import os

LINE = 'My config is one line printing hello world plus 399 lines of supervision, because last time it waved back.'

def main():
    # The harness reads the entry from a fixed output folder.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Echoing the line makes a manual run easy to eyeball.
    print(LINE)

if __name__ == "__main__":
    main()
