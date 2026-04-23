# flight-pricer Skill

A command-line interface (CLI) to search for flight prices using the Duffel API.

This skill has been structured as a professional-grade CLI tool, inspired by the quality standard of the `gog` skill.

## Prerequisites

- Python 3.7+ and `pip`.
- A Duffel API key.

## Installation

The skill is designed to be installed as a proper command-line tool within its own virtual environment. This isolates its dependencies and makes it available system-wide for the agent.

From the workspace root:

```bash
# 1. Activate the virtual environment
source flight-pricer/.venv/bin/activate

# 2. Perform an editable install
pip install -e flight-pricer/

# 3. Deactivate (optional, the command is now linked)
deactivate
```

This only needs to be done once.

## Setup

Before you can search for flights, you must configure the skill with your Duffel API key.

### `config set`

Securely saves your API key to `~/.config/flight-pricer/config.yaml`.

**Usage:**
```bash
flight-pricer config set --api-key <YOUR_DUFFEL_API_KEY>
```

## Commands

### `search`

Searches for flight offers based on the specified criteria. The command will automatically use the API key from your configuration.

**Usage:**
```bash
flight-pricer search [OPTIONS]
```

**Required Options:**

- `--from <IATA>`: Departure airport IATA code (e.g., `DTW`).
- `--to <IATA>`: Arrival airport IATA code (e.g., `MIA`).
- `--depart <YYYY-MM-DD>`: Departure date.

**Optional Options:**

- `--return <YYYY-MM-DD>`: Return date for a round-trip flight.
- `--passengers <number>`: Number of passengers (default: 1).
- `--max-stops <number>`: Maximum number of connections.
- `--non-stop`: A convenient alias for `--max-stops 0`.
- `--cabin <class>`: Cabin class. Choices: `economy`, `business`, `first`, `premium_economy`.

**Example:**

Search for a non-stop, first-class flight for one person from Detroit to Miami, departing April 6, 2026 and returning April 10, 2026.

```bash
flight-pricer search --from DTW --to MIA --depart 2026-04-06 --return 2026-04-10 --non-stop --cabin first
```

## [Additional Markdown]

### README.md

# flight-pricer

A professional-grade command-line interface (CLI) for searching flight prices using the Duffel API. This tool is designed for efficiency, security, and ease of use, both for direct user interaction and for integration with agents.

## Features

-   **World-Class CLI:** Proper command structure with subcommands (`search`, `config`).
-   **Secure Authentication:** Securely stores your Duffel API key in `~/.config/flight-pricer/config.yaml`. No hardcoded credentials.
-   **Comprehensive Search:** Filter flights by origin, destination, dates, cabin class, passenger count, and number of stops.
-   **Intuitive Aliases:** Includes convenient flags like `--non-stop`.
-   **Clean Output:** Displays results in a clean, human-readable table.
-   **Installable Package:** Packaged as a standard Python application, making `flight-pricer` available as a system command.

## Prerequisites

-   Python 3.7+
-   pip
-   A Duffel API Key ([Get one here](https://duffel.com/))

## Installation

1.  **Clone the repository (or ensure it is present in your workspace):**
    ```bash
    git clone https://github.com/jrojas537/flight-pricer.git
    cd flight-pricer
    ```

2.  **Create and activate a Python virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Perform an editable installation:**
    This command links the script into your path, making `flight-pricer` a globally available command within the activated environment.
    ```bash
    pip install -e .
    ```

## Configuration

Before you can search, you must set your Duffel API key. This only needs to be done once.

```bash
flight-pricer config set --api-key YOUR_DUFFEL_API_KEY
```
This command will create the configuration file and securely store your key.

## Usage

The primary command is `search`. It takes several options to define your flight search.

### Options

-   `--from <IATA>`: **(Required)** Departure airport IATA code (e.g., `DTW`).
-   `--to <IATA>`: **(Required)** Arrival airport IATA code (e.g., `MIA`).
-   `--depart <YYYY-MM-DD>`: **(Required)** Departure date.
-   `--return <YYYY-MM-DD>`: (Optional) Return date for a round-trip flight.
-   `--passengers <number>`: (Optional) Number of passengers (default: 1).
-   `--max-stops <number>`: (Optional) Maximum number of connections.
-   `--non-stop`: (Optional) A convenient alias for `--max-stops 0`.
-   `--cabin <class>`: (Optional) Cabin class. Choices: `economy`, `business`, `first`, `premium_economy`.

### Examples

**Search for a non-stop, first-class flight for one person:**
```bash
flight-pricer search --from DTW --to MIA --depart 2026-04-06 --return 2026-04-10 --non-stop --cabin first
```

**Search for a one-way economy flight for two passengers:**
```bash
flight-pricer search --from JFK --to LAX --depart 2026-08-15 --passengers 2 --cabin economy
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jrojas537",
  "slug": "flight-pricer",
  "displayName": "Flight Pricer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771293445469,
    "commit": "https://github.com/openclaw/skills/commit/9a6bbc880b54597d3b870ad4a8184af1f91bd40c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771214998480,
      "commit": "https://github.com/openclaw/skills/commit/f8dff59ee93fa28af1d06395e6e9b6ee857dbe80"
    }
  ]
}
```

### flight_pricer.egg-info/SOURCES.txt

```text
README.md
pyproject.toml
flight_pricer.egg-info/PKG-INFO
flight_pricer.egg-info/SOURCES.txt
flight_pricer.egg-info/dependency_links.txt
flight_pricer.egg-info/entry_points.txt
flight_pricer.egg-info/requires.txt
flight_pricer.egg-info/top_level.txt
```

### flight_pricer.egg-info/dependency_links.txt

```text

```

### flight_pricer.egg-info/entry_points.txt

```text
[console_scripts]
flight-pricer = flight_pricer:cli
```

### flight_pricer.egg-info/requires.txt

```text
click
requests
pyyaml
tabulate
```

### flight_pricer.egg-info/top_level.txt

```text
flight_pricer
```

### flight_pricer.py

```python
import os
import click
import yaml
import requests
import json
from datetime import datetime
from tabulate import tabulate

CONFIG_DIR = os.path.expanduser("~/.config/flight-pricer")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.yaml")
API_BASE_URL = "https://api.duffel.com/air/offer_requests"

def get_api_key():
    """Loads the API key from the config file."""
    try:
        with open(CONFIG_FILE, 'r') as f:
            config = yaml.safe_load(f)
            return config.get('api_key')
    except (FileNotFoundError, yaml.YAMLError):
        return None

def format_datetime(dt_string):
    """Formats ISO datetime string to a readable format."""
    if not dt_string:
        return "N/A"
    dt_obj = datetime.fromisoformat(dt_string)
    return dt_obj.strftime('%Y-%m-%d %I:%M %p')

def format_duration(duration_string):
    """Formats ISO 8601 duration string like 'PT2H38M' to '2h 38m'."""
    if not duration_string or not duration_string.startswith('PT'):
        return "N/A"
    duration_string = duration_string[2:]
    h_part = "0h"
    m_part = "0m"
    if 'H' in duration_string:
        parts = duration_string.split('H')
        h_part = f"{parts[0]}h"
        duration_string = parts[1]
    if 'M' in duration_string:
        m_part = f"{duration_string.replace('M', '')}m"
    return f"{h_part} {m_part}"


def display_offers(offers):
    """Parses and displays flight offers in a table."""
    headers = ["Airline", "Flight No.", "Depart", "Arrive", "Duration", "Price"]
    table_data = []

    for offer in offers:
        airline = offer['owner']['name']
        price = f"{offer['total_amount']} {offer['total_currency']}"
        
        # Assuming one slice for now for simplicity
        if offer['slices']:
            slice_info = offer['slices'][0]
            duration = format_duration(slice_info.get('duration'))
            if slice_info['segments']:
                segment = slice_info['segments'][0]
                flight_no = f"{segment['marketing_carrier']['iata_code']}{segment['marketing_carrier_flight_number']}"
                depart = format_datetime(segment.get('departing_at'))
                arrive = format_datetime(segment.get('arriving_at'))
            else:
                flight_no, depart, arrive = "N/A", "N/A", "N/A"
        else:
            duration, flight_no, depart, arrive = "N/A", "N/A", "N/A", "N/A"
            
        table_data.append([airline, flight_no, depart, arrive, duration, price])

    if not table_data:
        click.echo("No flight offers found.")
        return

    click.echo(tabulate(table_data, headers=headers, tablefmt="grid"))


@click.group()
def cli():
    """A CLI tool to price flights."""
    pass

@cli.group()
def config():
    """Manage the flight-pricer configuration."""
    pass

@config.command()
@click.option('--api-key', 'api_key', required=True, help='Your flight search API key.')
def set(api_key):
    """Sets and saves the API key."""
    os.makedirs(CONFIG_DIR, exist_ok=True)
    config_data = {'api_key': api_key}
    with open(CONFIG_FILE, 'w') as f:
        yaml.dump(config_data, f)
    click.echo(f"Configuration saved to {CONFIG_FILE}")

@cli.command()
@click.option('--from', 'from_iata', required=True, help='Departure airport IATA code.')
@click.option('--to', 'to_iata', required=True, help='Arrival airport IATA code.')
@click.option('--depart', 'depart_date', required=True, help='Departure date (YYYY-MM-DD).')
@click.option('--return', 'return_date', help='Return date for round-trip (YYYY-MM-DD).')
@click.option('--passengers', default=1, type=int, help='Number of passengers.')
@click.option('--max-stops', 'max_connections', default=None, type=int, help='Maximum number of stops (0 for non-stop).')
@click.option('--non-stop', 'non_stop_flag', is_flag=True, help='Alias for --max-stops 0.')
@click.option('--cabin', 'cabin_class', type=click.Choice(['economy', 'business', 'first', 'premium_economy']), help='Cabin class.')
def search(from_iata, to_iata, depart_date, return_date, passengers, max_connections, non_stop_flag, cabin_class):
    """Searches for flight prices with the specified criteria."""
    api_key = get_api_key()
    if not api_key:
        click.echo("API key not found. Please configure it using 'flight-pricer config set --api-key YOUR_KEY'")
        return

    final_max_connections = max_connections
    if non_stop_flag:
        final_max_connections = 0

    headers = {
        "Accept-Encoding": "gzip",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Duffel-Version": "v2",
        "Authorization": f"Bearer {api_key}"
    }

    slices = [
        {"origin": from_iata, "destination": to_iata, "departure_date": depart_date}
    ]
    if return_date:
        slices.append({"origin": to_iata, "destination": from_iata, "departure_date": return_date})

    passenger_list = [{"type": "adult"}] * passengers

    payload = {
        "data": {
            "slices": slices,
            "passengers": passenger_list
        }
    }
    
    if cabin_class:
        payload['data']['cabin_class'] = cabin_class
    if final_max_connections is not None:
        payload['data']['max_connections'] = final_max_connections
    
    click.echo("Searching for flights...")
    
    try:
        response = requests.post(API_BASE_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        response_data = response.json()
        offers = response_data.get('data', {}).get('offers', [])
        display_offers(offers)

    except requests.exceptions.HTTPError as err:
        click.echo(f"HTTP Error: {err}")
        click.echo("--- Error Response Body ---")
        try:
            click.echo(json.dumps(err.response.json(), indent=2))
        except json.JSONDecodeError:
            click.echo(err.response.text)
    except requests.exceptions.RequestException as e:
        click.echo(f"An error occurred: {e}")

if __name__ == '__main__':
    cli()
```

### package.json

```json
{
  "name": "flight-pricer",
  "version": "1.0.1",
  "description": "Search for flight options and prices using the Duffel API.",
  "author": "jrojas537@gmail.com"
}
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "flight-pricer"
version = "1.0.0"
authors = [
  { name="J R", email="jrojas537@gmail.com" },
]
description = "A CLI for searching flight prices via the Duffel API."
readme = "README.md"
requires-python = ">=3.7"
classifiers = [
    "Programming Language :: Python :: 3",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
]
dependencies = [
    "click",
    "requests",
    "pyyaml",
    "tabulate",
]

[project.scripts]
flight-pricer = "flight_pricer:cli"
```

### requirements.txt

```text
click
requests
pyyaml
tabulate
```

