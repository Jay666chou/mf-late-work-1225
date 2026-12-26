from pathlib import Path

TEXT = "I'm late because my dog refused to walk past the mailbox until I explained its job to him again."


def main():
    output_dir = Path('/output')
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / 'entry.txt').write_text(TEXT, encoding='utf-8')


if __name__ == '__main__':
    main()
