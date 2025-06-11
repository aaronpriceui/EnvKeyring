
import argparse
from pathlib import Path
from .storage import FileStorage
from .crypto import seal, open_seal

DEFAULT_FILE = Path.home() / '.envkeyring' / 'secrets.json'

def main(argv=None):
    p = argparse.ArgumentParser(prog='envkey')
    p.add_argument('--file', type=Path, default=DEFAULT_FILE)
    sub = p.add_subparsers(dest='cmd', required=True)

    addp = sub.add_parser('set')
    addp.add_argument('ns')
    addp.add_argument('key')
    addp.add_argument('value')

    getp = sub.add_parser('get')
    getp.add_argument('ns')
    getp.add_argument('key')
    getp.add_argument('--raw', action='store_true')

    delp = sub.add_parser('del')
    delp.add_argument('ns')
    delp.add_argument('key')

    lsp = sub.add_parser('ls')
    lsp.add_argument('ns', nargs='?')

    args = p.parse_args(argv)
    store = FileStorage(args.file)

    if args.cmd == 'set':
        store.set(args.ns, args.key, seal(args.value))
        return 0
    if args.cmd == 'get':
        val = store.get(args.ns, args.key)
        if val is None:
            print('')
            return 1
        print(val if args.raw else open_seal(val))
        return 0
    if args.cmd == 'del':
        store.delete(args.ns, args.key)
        return 0
    if args.cmd == 'ls':
        if args.ns:
            for k in store.list_keys(args.ns):
                print(k)
        else:
            for n in store.list_ns():
                print(n)
        return 0

if __name__ == '__main__':
    raise SystemExit(main())

# minor opt: keep argv None path

