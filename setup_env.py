"""Create local credentials once. Never publish .env."""
from pathlib import Path
import secrets
if __name__ == '__main__':
    source = Path(__file__).with_name('.env.example')
    with source.with_name('.env').open('x',encoding='utf8') as out:
        for row in source.read_text().splitlines():
            print(row+(secrets.token_hex(32) if row.endswith('=') else ''),file=out)
    print('Created .env. Keep it private and retain it with your volumes.')
