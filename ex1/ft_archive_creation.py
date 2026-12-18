#!/usr/bin/env python3

import sys


def main() -> None:
    if len(sys.argv) < 2:
        print(f'Usage: {sys.argv[0]} <file>')
    elif len(sys.argv) == 2:
        file_path: str = sys.argv[1]
        print('=== Cyber Archives Recovery & Preservation ===')
        print(f'Accessing file \'{file_path}\'')

        original_content: str = ''
        file_handler = None
        try:
            file_handler = open(file_path, 'r')
            print('---\n')
            original_content = file_handler.read()
            print(original_content)
            print('---')
        except Exception as e:
            print(f'Error opening file \'{file_path}\': {e}')
        finally:
            if file_handler is not None:
                file_handler.close()
                print(f'File \'{file_path}\' closed.\n')

        print('Transform data:')
        print('---\n')
        transformed_lines: list[str] = []
        for line in original_content.splitlines():
            transformed_lines.append(line + '#')
        new_content: str = '\n'.join(transformed_lines) + '\n'
        print(new_content)
        print('---')

        save_path: str = input('Enter new file name (or empty): ')
        if not save_path:
            print('Not saving data')
        else:
            print(f'Saving data to \'{save_path}\'')
            write_handler = None
            try:
                write_handler = open(save_path, 'w')
                write_handler.write(new_content)
                print(f'Data saved in file \'{save_path}\'\n')
            except Exception as e:
                print(f'Error saving to file \'{save_path}\': {e}')
            finally:
                if write_handler is not None:
                    write_handler.close()


if __name__ == '__main__':
    main()
