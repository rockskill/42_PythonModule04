#!/usr/bin/env python3

from typing import Tuple


def secure_archive(
        filename: str,
        action: str = 'read',
        content: str = ''
) -> Tuple[bool, str]:
    try:
        if action == 'read':
            with open(filename, 'r') as file:
                data: str = file.read()
                return True, data
        elif action == 'write':
            with open(filename, 'w') as file:
                file.write(content)
                return True, 'Content successfully written to file'
        return False, f'Unknown action: {action}'
    except Exception as e:
        return False, str(e)


def main() -> None:
    print('=== Cyber Archives Security ===\n')

    print('Using \'secure_archive\' to read from a nonexistent file:')
    print(secure_archive('/non/existing/file', 'read'))
    print()

    print('Using \'secure_archive\' to read from inaccessible file:')
    print(secure_archive('/etc/shadow', 'read'))
    print()

    print('Using \'secure_archive\' to read from a regular file:')
    regular = secure_archive('ancient_fragment.txt', 'read')
    print(regular)
    print()

    if regular[0]:
        print('Using \'secure_archive\' to write previous content\
 to a new file:')
        vault = secure_archive('vault_backup.txt', 'write', regular[1])
        print(vault)


if __name__ == '__main__':
    main()
