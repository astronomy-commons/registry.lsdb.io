import sys
from collections import Counter

from common import ROOT_DIR, ResourceError, read_resources


def _run():
    resources = read_resources(ROOT_DIR)
    print(len(resources), "resources found and everything is peachy")
    peachy = True

    identifiers = [r["identifier"] for r in resources.values()]
    duplicates = [item for item, count in Counter(identifiers).items() if count > 1]
    if len(duplicates) > 0:
        print("-- Contains duplicate identifiers")
        peachy = False

    short_names = [r["shortName"] for r in resources.values()]
    duplicates = [item for item, count in Counter(short_names).items() if count > 1]
    if len(duplicates) > 0:
        print(f"-- Contains duplicate shortNames ({duplicates})")
        peachy = False

    too_long = [i for i in short_names if len(i) > 16]
    if len(too_long) > 0:
        print(f"-- Contains shortNames that are too long ({too_long})")
        peachy = False

    if not peachy:
        raise ResourceError("Some things went wrong")


if __name__ == "__main__":
    try:
        _run()
    except ResourceError as e:
        sys.exit(str(e))
