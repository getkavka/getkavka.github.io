import json
import os
from datetime import datetime, timezone
from urllib.request import urlopen


APP_ID = 6852076233
STORE_URL = f'https://apps.apple.com/app/id{APP_ID}'


def listed(country):
    with urlopen(f'https://itunes.apple.com/lookup?id={APP_ID}&country={country}', timeout=15) as response:
        results = json.load(response)['results']
    return any(
        app['trackId'] == APP_ID and app['bundleId'] == 'org.kavka.app'
        and datetime.fromisoformat(app['releaseDate']) <= datetime.now(timezone.utc)
        for app in results
    )


def main():
    scheduled = os.environ.get('GITHUB_EVENT_NAME') == 'schedule'
    publish = not scheduled
    for lang, country, path in [('en', 'us', ''), ('pl', 'pl', 'pl/')]:
        available = listed(country)
        print(f'{lang}={STORE_URL if available else ""}')
        if scheduled and available:
            with urlopen(f'https://getkavka.github.io/{path}', timeout=15) as response:
                if f'href="{STORE_URL}"' not in response.read().decode():
                    publish = True
    print(f'publish={str(publish).lower()}')


if __name__ == '__main__':
    main()
