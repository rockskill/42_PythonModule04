#!/usr/bin/env python3

import sys


def main() -> None:
    if len(sys.argv) == 2:
        file_path: str = sys.argv[1]
        print('=== Cyber Archives Recovery ===')
        print(f'Accessing file \'{file_path}\'')

        file_handler = None
        try:
            file_handler = open(file_path, 'r')
            print('---')
            content: str = file_handler.read()
            print(content, end='' if content.endswith('\n') else '\n')
            print('---')
        except Exception as e:
            print(f'Error opening file \'{file_path}\': {e}\n')
        finally:
            if file_handler is not None:
                file_handler.close()
                print(f'File \'{file_path}\' closed.')
    else:
        print(f'Usage: {sys.argv[0]} <file>\n')


if __name__ == '__main__':
    main()
