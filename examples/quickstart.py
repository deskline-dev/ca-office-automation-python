"""Quickstart: list clients from a connected CA Office Automation account.

Run with DESKLINE_API_KEY set and an end user ID:
    python examples/quickstart.py cons_...
"""

import sys

from deskline_ca_office_automation import DesklineCaOfficeAutomationClient


def main() -> None:
    client = DesklineCaOfficeAutomationClient()
    api = client.for_consumer(sys.argv[1])
    for record in api.iterate_clients(limit=50):
        print(record["id"])


if __name__ == "__main__":
    main()
