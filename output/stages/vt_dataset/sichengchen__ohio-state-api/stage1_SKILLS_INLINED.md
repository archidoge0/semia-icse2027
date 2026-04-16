---
name: ohio-state-api
description: Get public data from The Ohio State University Content APIs (content.osu.edu) across campus services (bus, buildings, dining, events, academic calendar, libraries, rec sports, parking, directory, student orgs, athletics, food trucks, BuckID merchants). Use when you need OSU campus data, want to build an OSU data feature, or need a repeatable way to fetch/inspect OSU API JSON.
compatibility: Requires outbound internet access to content.osu.edu. Optional: Node.js + npm for the bundled MCP server.
---

## What to use

### Option A: Direct HTTP fetch (quickest)

Use the bundled fetch helper to pull JSON from OSU Content APIs.

- Fetch by full URL:
  - `node ohio-state-api/scripts/osu-fetch.mjs https://content.osu.edu/v2/api/v1/dining/locations`
- Fetch by service + path:
  - `node ohio-state-api/scripts/osu-fetch.mjs --service dining --path /locations`

Note: `--path` can be passed with or without a leading `/` (both work).

If the response is large, add `--extract <dot.path>` (e.g. `--extract data`) to print only a subtree.

### Option A2: curl (no Node required)

If you just want raw JSON and have `curl` available, reference `ohio-state-api/references/OSU_API.md`:

- Full URL:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations'`
- With query params:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/classes/search?q=cse&p=1'`

Optional: pipe to `jq` for readability:
- `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations' | jq .`

### Option B: MCP server (best for MCP-compatible clients)

This skill bundles the original MCP server under `ohio-state-api/mcp-server/`.

Build it:
- `cd ohio-state-api/mcp-server && npm install && npm run build`

Then configure your MCP client to run:
- command: `node`
- args: `["/ABSOLUTE/PATH/TO/ohio-state-api/mcp-server/build/index.js"]`

After it’s running, use tools like:
- `get_bus_routes`, `get_bus_vehicles`
- `get_buildings`, `search_buildings`, `get_building_details`
- `get_dining_locations`, `get_dining_menu`
- `get_campus_events`, `get_events_by_date_range`
- `search_classes`
- `get_parking_availability`

(See `ohio-state-api/mcp-server/README.md` and the tool definitions in `ohio-state-api/mcp-server/src/` for the full list.)

## Recommended workflow for “get OSU data” requests

1. Identify the service area (dining, bus, buildings, events, etc.).
2. Prefer a list/search endpoint first, then follow IDs into detail endpoints.
3. For time-based data, always include both:
   - the query window (absolute dates/times), and
   - the retrieval timestamp.
4. When returning data to a user, summarize key fields and attach the raw JSON as an artifact when possible.

## Common base URLs (public)

These are used by the bundled MCP server and work with `osu-fetch.mjs`:

- Athletics: `https://content.osu.edu/v3/athletics`
- Bus: `https://content.osu.edu/v2/bus`
- Buildings: `https://content.osu.edu/v2/api`
- Calendar: `https://content.osu.edu/v2/calendar`
- Classes: `https://content.osu.edu/v2/classes`
- Dining: `https://content.osu.edu/v2/api/v1/dining`
- Directory: `https://content.osu.edu`
- Events: `https://content.osu.edu/v2`
- Food trucks: `https://content.osu.edu/v2/foodtruck`
- Library: `https://content.osu.edu/v2/library`
- Merchants: `https://content.osu.edu/v2`
- Parking: `https://content.osu.edu/v2/parking/garages`
- Rec sports: `https://content.osu.edu/v3`
- Student orgs: `https://content.osu.edu/v2/student-org`

## Examples (copy/paste)

- Dining locations:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations'`
- Parking availability:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/parking/garages/availability'`
- Buildings “search” (filter client-side with `jq`):
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/buildings' | jq -r '.data.buildings[] | select((.name // \"\") | test(\"union\";\"i\")) | \"\\(.buildingNumber)\\t\\(.name)\"'`

## Extra reference

- API reference: `ohio-state-api/references/OSU_API.md`

## [Additional Markdown]

### mcp-server/README.md

# OSU MCP Server

A comprehensive MCP (Model Context Protocol) server that provides access to The Ohio State University's content APIs across multiple campus services including transportation, academics, dining, recreation, libraries, events, and more.

## Features

This server provides **50+ tools** across **14 different service categories** for LLMs:

### Athletics
- **get_athletics_all**: Get information about all OSU athletics programs and schedules
- **search_sports**: Search for specific sports or teams
- **get_sport_by_gender**: Find sports programs by gender
- **get_upcoming_games**: Get upcoming games and events across all sports

### Buildings
- **get_buildings**: Get information about all OSU buildings
- **search_buildings**: Search for buildings by name or building number
- **get_building_details**: Get detailed information about a specific building
- **find_room_type**: Find buildings with specific room types (lactation, sanctuary, wellness, gender inclusive restrooms)

### Bus Transportation
- **get_bus_routes**: Get information about all OSU bus routes
- **get_bus_stops**: Get stops and route information for a specific bus line
- **get_bus_vehicles**: Get real-time vehicle locations for a specific route

### Academic Calendar & Holidays
- **get_academic_calendar**: Get the academic calendar with important dates
- **get_university_holidays**: Get university holidays
- **search_calendar_events**: Search for specific events in the academic calendar
- **get_holidays_by_year**: Get holidays for a specific year

### Classes
- **search_classes**: Search for OSU classes by keyword, subject, instructor, etc.

### Campus Events
- **get_campus_events**: Get information about all campus events
- **search_campus_events**: Search for campus events by title or description
- **get_events_by_tag**: Find events by specific tags or categories
- **get_events_by_location**: Find events at a specific location
- **get_events_by_date_range**: Find events within a specific date range

### Dining
- **get_dining_locations**: Get all OSU dining locations with basic information
- **get_dining_locations_with_menus**: Get dining locations with menu section information
- **get_dining_menu**: Get detailed menu items for a specific dining location section

### University Directory & People Search
- **get_university_directory**: Get the university directory information
- **search_people**: Search for people in the OSU directory by first and/or last name

### Food Trucks
- **get_foodtruck_events**: Get information about all food truck events on campus
- **search_foodtrucks**: Search for food trucks by name or cuisine type
- **get_foodtrucks_by_location**: Find food trucks at a specific location

### Library Services
- **get_library_locations**: Get information about all OSU library locations
- **search_library_locations**: Search for library locations by name
- **get_library_rooms**: Get information about all available library study rooms
- **search_library_rooms**: Search for library study rooms by name or location
- **get_rooms_by_capacity**: Find library study rooms by capacity
- **get_rooms_with_amenities**: Find library study rooms with specific amenities

### BuckID Merchants
- **get_buckid_merchants**: Get information about all merchants that accept BuckID
- **search_merchants**: Search for merchants by name or category
- **get_merchants_by_food_type**: Find merchants by food/cuisine type
- **get_merchants_with_meal_plan**: Find merchants that accept meal plans

### Parking
- **get_parking_availability**: Get real-time parking availability for all OSU parking garages

### Recreation Sports
- **get_recsports_facilities**: Get information about all OSU recreation sports facilities
- **search_recsports_facilities**: Search for recreation sports facilities by name
- **get_facility_details**: Get detailed information about a specific recreation facility
- **get_facility_hours**: Get current operating hours for all recreation facilities
- **get_facility_events**: Get scheduled events for recreation sports facilities

### Student Organizations
- **get_student_organizations**: Get information about all student organizations
- **search_student_orgs**: Search for student organizations by name or keywords
- **get_orgs_by_type**: Find student organizations by type or category
- **get_orgs_by_career_level**: Find organizations for specific career levels

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   npm install
   ```
3. Build the server:
   ```bash
   npm run build
   ```

## Usage

### With Claude Desktop

Add this server to your Claude Desktop configuration file:

**On macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

**On Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "osu": {
      "command": "node",
      "args": ["/path/to/ohio-state-mcp-server/build/index.js"]
    }
  }
}
```

### Standalone Usage

You can also run the server directly:

```bash
npm start
```

## Development

To run in development mode with automatic rebuilding:

```bash
npm run dev
```

## API Information

This server uses The Ohio State University's content APIs.

## License

MIT

### references/OSU_API.md

# OSU Contents API Reference 

It is not an official documentation.

## Athletics

Base URL: `https://content.osu.edu/v3/athletics`

- `GET /all`  
  Returns athletics programs and schedules.

## Buildings

Base URL: `https://content.osu.edu/v2/api/buildings`

- `GET /`  
  Returns building data including addresses, departments, and room metadata.

## Bus Transportation

Base URL: `https://content.osu.edu/v2/bus`

- `GET /routes/`  
  Returns all bus routes/lines.
- `GET /routes/{route_code}`  
  Returns stop and route details for a specific line.
- `GET /routes/{route_code}/vehicles`  
  Returns real-time vehicle locations for a specific line.

## Academic Calendar & Holidays

Base URL: `https://content.osu.edu/v2/calendar`

- `GET /academic`  
  Returns academic calendar events.
- `GET /holidays`  
  Returns university holidays.

## Classes

Base URL: `https://content.osu.edu/v2/classes`

- `GET /search`  
  Query parameters:
  - `q` (required): search string
  - `p`: page number (default 1)
  - `term`: term code (e.g. 1162, 1164, 1168)
  - `campus`: campus code (e.g. COL, LMA, MAN, MRN, NWK)
  - `subject`: subject code (e.g. CSE, MATH, ENGR)
  - `academic-career`: UGRD, GRAD, DENT, LAW, MED, VET
  - `academic-program`: program code (e.g. ENG, ASC, AGR)
  - `component`: LEC, LAB, REC, SEM, IND, CLN, FLD
  - `catalog-number`: catalog number range (e.g. 1xxx, 2xxx)
  - `instruction-mode`: P, DL, BL

## Directory & People Search

Base URL: `https://content.osu.edu`

- `GET /v3/managed-json/universityDirectory`  
  Returns the university directory data set.
- `GET /v2/people/search?firstname={firstname}&lastname={lastname}`  
  Returns people search results. At least one of `firstname` or `lastname` is required.

## Campus Events

Base URL: `https://content.osu.edu/v2/events`

- `GET /`  
  Returns campus event listings.

## Dining

Base URL: `https://content.osu.edu/v2/api/v1/dining`

- `GET /locations`  
  Returns dining locations.
- `GET /locations/menus`  
  Returns locations with menu section metadata.
- `GET /full/menu/section/{section_id}`  
  Returns menu items for a section.

## Food Trucks

Base URL: `https://content.osu.edu/v2/foodtruck`

- `GET /events`  
  Returns food truck events.

## Library Services

Base URL: `https://content.osu.edu/v2/library`

- `GET /locations`  
  Returns library locations.
- `GET /roomreservation/api/v1/rooms`  
  Returns study rooms and reservation metadata.

## BuckID Merchants

Base URL: `https://content.osu.edu/v2/merchants`

- `GET /`  
  Returns merchant listings and metadata.

## Parking

Base URL: `https://content.osu.edu/v2/parking/garages`

- `GET /availability`  
  Returns real-time garage availability.

## Recreation Sports

Base URL: `https://content.osu.edu/v3/recsports`

- `GET /`  
  Returns recreation facilities, hours, and events.

## Student Organizations

Base URL: `https://content.osu.edu/v2/student-org`

- `GET /all`  
  Returns student organization listings and metadata.

### references/endpoints.md

# OSU Content API endpoints (quick reference)

These endpoints are public and are the ones used by the bundled MCP server (`ohio-state-api/mcp-server/src/`).

## Base URLs by service

- `athletics`: `https://content.osu.edu/v3/athletics`
- `bus`: `https://content.osu.edu/v2/bus`
- `buildings`: `https://content.osu.edu/v2/api`
- `calendar`: `https://content.osu.edu/v2/calendar`
- `classes`: `https://content.osu.edu/v2/classes`
- `dining`: `https://content.osu.edu/v2/api/v1/dining`
- `directory`: `https://content.osu.edu`
- `events`: `https://content.osu.edu/v2`
- `foodtrucks`: `https://content.osu.edu/v2/foodtruck`
- `library`: `https://content.osu.edu/v2/library`
- `merchants`: `https://content.osu.edu/v2`
- `parking`: `https://content.osu.edu/v2/parking/garages`
- `recsports`: `https://content.osu.edu/v3`
- `studentorgs`: `https://content.osu.edu/v2/student-org`

## Tips

- Prefer calling the MCP tools when you want stable, named operations (search, detail, by-date-range).
- Prefer direct HTTP (`osu-fetch.mjs`) when you already know the endpoint and want raw JSON quickly.
- When debugging an MCP tool, look up its handler in `ohio-state-api/mcp-server/src/*.ts` and call the exact URL you see there.



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sichengchen",
  "slug": "ohio-state-api",
  "displayName": "Ohio State API",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770498745905,
    "commit": "https://github.com/openclaw/skills/commit/f0e86a24df4ffb8c5b89257fc4601b36ff89cfe7"
  },
  "history": []
}
```

### mcp-server/package.json

```json
{
  "name": "osu-mcp-server",
  "version": "1.0.0",
  "description": "MCP server for The Ohio State University (bus, buildings, classes, dining, parking, etc.)",
  "main": "build/index.js",
  "type": "module",
  "scripts": {
    "build": "tsc",
    "start": "node build/index.js",
    "dev": "tsc --watch"
  },
  "keywords": [
    "mcp",
    "ohio-state",
    "university",
    "api"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.17.1"
  },
  "devDependencies": {
    "@types/node": "^20.19.9",
    "typescript": "^5.9.2"
  },
  "bin": {
    "osu-mcp-server": "build/index.js"
  }
}
```

### mcp-server/src/athletics.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v3/athletics";

export const athleticsTools: Tool[] = [
  {
    name: "get_athletics_all",
    description: "Get information about all OSU athletics programs and schedules",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_sports",
    description: "Search for specific sports or teams",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for sport name or team"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_sport_by_gender",
    description: "Find sports programs by gender",
    inputSchema: {
      type: "object",
      properties: {
        gender: {
          type: "string",
          description: "Gender category: men, women, or mixed",
          enum: ["men", "women", "mixed"]
        }
      },
      required: ["gender"]
    }
  },
  {
    name: "get_upcoming_games",
    description: "Get upcoming games and events across all sports",
    inputSchema: {
      type: "object",
      properties: {
        sport: {
          type: "string",
          description: "Optional: filter by specific sport name"
        }
      },
      required: []
    }
  }
];

export async function handleAthleticsTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_athletics_all":
        const athleticsResponse = await fetch(`${BASE_URL}/all`);
        const athleticsData = await athleticsResponse.json();
        const processedAthleticsData = addLocalTimeToResponse(athleticsData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Athletics (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedAthleticsData, null, 2)}`
          }]
        };

      case "search_sports":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/all`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data) {
          throw new Error("Invalid response format from athletics API");
        }

        const filteredSports = Object.entries(searchData.data).reduce((acc: any, [key, sport]: [string, any]) => {
          if (sport.title?.toLowerCase().includes(query.toLowerCase()) ||
              sport.abbreviation?.toLowerCase().includes(query.toLowerCase())) {
            acc[key] = sport;
          }
          return acc;
        }, {});

        const searchResult = {
          ...searchData,
          data: filteredSports
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Sports matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_sport_by_gender":
        const { gender } = args;
        const genderResponse = await fetch(`${BASE_URL}/all`);
        const genderData = await genderResponse.json();
        
        if (!genderData.data) {
          throw new Error("Invalid response format from athletics API");
        }

        const genderSports = Object.entries(genderData.data).reduce((acc: any, [key, sport]: [string, any]) => {
          if (sport.gender?.toLowerCase() === gender.toLowerCase()) {
            acc[key] = sport;
          }
          return acc;
        }, {});

        const genderResult = {
          ...genderData,
          data: genderSports
        };

        const processedGenderData = addLocalTimeToResponse(genderResult);
        
        return {
          content: [{
            type: "text",
            text: `${gender} sports (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedGenderData, null, 2)}`
          }]
        };

      case "get_upcoming_games":
        const { sport } = args;
        const gamesResponse = await fetch(`${BASE_URL}/all`);
        const gamesData = await gamesResponse.json();
        
        if (!gamesData.data) {
          throw new Error("Invalid response format from athletics API");
        }

        const upcomingGames: any[] = [];
        
        Object.entries(gamesData.data).forEach(([key, sportData]: [string, any]) => {
          if (sport && !sportData.title?.toLowerCase().includes(sport.toLowerCase())) {
            return;
          }
          
          if (sportData.upcomingEvents && Array.isArray(sportData.upcomingEvents)) {
            sportData.upcomingEvents.forEach((event: any) => {
              upcomingGames.push({
                sport: sportData.title,
                gender: sportData.gender,
                ...event
              });
            });
          }
        });

        const gamesResult = {
          ...gamesData,
          data: {
            upcomingGames: upcomingGames.slice(0, 50) // Limit to first 50 games
          }
        };

        const processedGamesData = addLocalTimeToResponse(gamesResult);
        
        return {
          content: [{
            type: "text",
            text: `Upcoming games${sport ? ` for ${sport}` : ''} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedGamesData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown athletics tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/buildings.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/api";

export const buildingTools: Tool[] = [
  {
    name: "get_buildings",
    description: "Get information about all OSU buildings including addresses, locations, departments, and room details",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_buildings",
    description: "Search for buildings by name or building number",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for building name or building number"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_building_details",
    description: "Get detailed information about a specific building including rooms, departments, and special spaces",
    inputSchema: {
      type: "object",
      properties: {
        building_number: {
          type: "string",
          description: "Building number to get details for"
        }
      },
      required: ["building_number"]
    }
  },
  {
    name: "find_room_type",
    description: "Find buildings that contain specific room types (lactation rooms, sanctuaries, wellness spaces, gender inclusive restrooms)",
    inputSchema: {
      type: "object",
      properties: {
        room_type: {
          type: "string",
          description: "Type of room to search for",
          enum: ["lactation", "sanctuary", "wellness", "gender_inclusive_restroom"]
        }
      },
      required: ["room_type"]
    }
  }
];

export async function handleBuildingTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_buildings":
        const buildingsResponse = await fetch(`${BASE_URL}/buildings`);
        const buildingsData = await buildingsResponse.json();
        const processedBuildingsData = addLocalTimeToResponse(buildingsData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Buildings (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedBuildingsData, null, 2)}`
          }]
        };

      case "search_buildings":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/buildings`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data || !searchData.data.buildings) {
          throw new Error("Invalid response format from buildings API");
        }

        const filteredBuildings = searchData.data.buildings.filter((building: any) => 
          building.name?.toLowerCase().includes(query.toLowerCase()) ||
          building.buildingNumber?.toLowerCase().includes(query.toLowerCase())
        );

        const searchResult = {
          ...searchData,
          data: {
            ...searchData.data,
            buildings: filteredBuildings
          }
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Buildings matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_building_details":
        const { building_number } = args;
        const detailsResponse = await fetch(`${BASE_URL}/buildings`);
        const detailsData = await detailsResponse.json();
        
        if (!detailsData.data || !detailsData.data.buildings) {
          throw new Error("Invalid response format from buildings API");
        }

        const building = detailsData.data.buildings.find((b: any) => 
          b.buildingNumber === building_number
        );

        if (!building) {
          throw new Error(`Building with number "${building_number}" not found`);
        }

        const buildingResult = {
          ...detailsData,
          data: {
            ...detailsData.data,
            buildings: [building]
          }
        };

        const processedBuildingData = addLocalTimeToResponse(buildingResult);
        
        return {
          content: [{
            type: "text",
            text: `Details for Building ${building_number} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedBuildingData, null, 2)}`
          }]
        };

      case "find_room_type":
        const { room_type } = args;
        const roomTypeResponse = await fetch(`${BASE_URL}/buildings`);
        const roomTypeData = await roomTypeResponse.json();
        
        if (!roomTypeData.data || !roomTypeData.data.buildings) {
          throw new Error("Invalid response format from buildings API");
        }

        const roomTypeMap = {
          "lactation": "lactationRooms",
          "sanctuary": "sanctuaries", 
          "wellness": "wellnessSpaceRooms",
          "gender_inclusive_restroom": "genderInclusiveRestrooms"
        };

        const roomField = roomTypeMap[room_type as keyof typeof roomTypeMap];
        if (!roomField) {
          throw new Error(`Invalid room type: ${room_type}`);
        }

        const buildingsWithRooms = roomTypeData.data.buildings.filter((building: any) => 
          building[roomField] && building[roomField].length > 0
        );

        const roomTypeResult = {
          ...roomTypeData,
          data: {
            ...roomTypeData.data,
            buildings: buildingsWithRooms
          }
        };

        const processedRoomTypeData = addLocalTimeToResponse(roomTypeResult);
        
        return {
          content: [{
            type: "text",
            text: `Buildings with ${room_type.replace('_', ' ')} rooms (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedRoomTypeData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown building tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/bus.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/bus";

const BUS_ROUTES = {
  "ACK": "Ackerman Shuttle",
  "BE": "Buckeye Express",
  "CC": "Campus Connector",
  "CLS": "Campus Loop South",
  "ER": "East Residential",
  "MC": "Medical Center",
  "MM": "Morehouse to Med Center Shuttle",
  "NWC": "Northwest Connector",
  "WMC": "Wexner Medical Center Shuttle"
};

export const busTools: Tool[] = [
  {
    name: "get_bus_routes",
    description: "Get information about all OSU bus routes/lines",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "get_bus_stops",
    description: "Get all stops and route information for a specific bus line",
    inputSchema: {
      type: "object",
      properties: {
        route_code: {
          type: "string",
          description: "Bus route code (ACK, BE, CC, CLS, ER, MC, MM, NWC, WMC)",
          enum: ["ACK", "BE", "CC", "CLS", "ER", "MC", "MM", "NWC", "WMC"]
        }
      },
      required: ["route_code"]
    }
  },
  {
    name: "get_bus_vehicles",
    description: "Get real-time vehicle/bus locations for a specific route",
    inputSchema: {
      type: "object",
      properties: {
        route_code: {
          type: "string",
          description: "Bus route code (ACK, BE, CC, CLS, ER, MC, MM, NWC, WMC)",
          enum: ["ACK", "BE", "CC", "CLS", "ER", "MC", "MM", "NWC", "WMC"]
        }
      },
      required: ["route_code"]
    }
  }
];

export async function handleBusTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_bus_routes":
        const routesResponse = await fetch(`${BASE_URL}/routes/`);
        const routesData = await routesResponse.json();
        const processedRoutesData = addLocalTimeToResponse(routesData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Bus Routes (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedRoutesData, null, 2)}`
          }]
        };

      case "get_bus_stops":
        const { route_code } = args;
        if (!BUS_ROUTES[route_code as keyof typeof BUS_ROUTES]) {
          throw new Error(`Invalid route code: ${route_code}`);
        }
        
        const stopsResponse = await fetch(`${BASE_URL}/routes/${route_code}`);
        const stopsData = await stopsResponse.json();
        const processedStopsData = addLocalTimeToResponse(stopsData);
        
        return {
          content: [{
            type: "text", 
            text: `Bus stops for ${BUS_ROUTES[route_code as keyof typeof BUS_ROUTES]} (${route_code}) - Retrieved at ${getCurrentEasternTime()} Eastern Time:\n${JSON.stringify(processedStopsData, null, 2)}`
          }]
        };

      case "get_bus_vehicles":
        const { route_code: vehicleRoute } = args;
        if (!BUS_ROUTES[vehicleRoute as keyof typeof BUS_ROUTES]) {
          throw new Error(`Invalid route code: ${vehicleRoute}`);
        }
        
        const vehiclesResponse = await fetch(`${BASE_URL}/routes/${vehicleRoute}/vehicles`);
        const vehiclesData = await vehiclesResponse.json();
        const processedVehiclesData = addLocalTimeToResponse(vehiclesData);
        
        return {
          content: [{
            type: "text",
            text: `Current vehicles on ${BUS_ROUTES[vehicleRoute as keyof typeof BUS_ROUTES]} (${vehicleRoute}) - Retrieved at ${getCurrentEasternTime()} Eastern Time:\n${JSON.stringify(processedVehiclesData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown bus tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/calendar.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/calendar";

export const calendarTools: Tool[] = [
  {
    name: "get_academic_calendar",
    description: "Get the academic calendar with important dates",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "get_university_holidays",
    description: "Get university holidays",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_calendar_events",
    description: "Search for specific events in the academic calendar",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for calendar events"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_holidays_by_year",
    description: "Get holidays for a specific year",
    inputSchema: {
      type: "object",
      properties: {
        year: {
          type: "number",
          description: "Year to get holidays for"
        }
      },
      required: ["year"]
    }
  }
];

export async function handleCalendarTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_academic_calendar":
        const calendarResponse = await fetch(`${BASE_URL}/academic`);
        const calendarData = await calendarResponse.json();
        const processedCalendarData = addLocalTimeToResponse(calendarData);
        
        return {
          content: [{
            type: "text",
            text: `Academic Calendar (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedCalendarData, null, 2)}`
          }]
        };

      case "get_university_holidays":
        const holidaysResponse = await fetch(`${BASE_URL}/holidays`);
        const holidaysData = await holidaysResponse.json();
        const processedHolidaysData = addLocalTimeToResponse(holidaysData);
        
        return {
          content: [{
            type: "text",
            text: `University Holidays (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedHolidaysData, null, 2)}`
          }]
        };

      case "search_calendar_events":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/academic`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data) {
          throw new Error("Invalid response format from academic calendar API");
        }

        const filteredEvents = searchData.data.filter((event: any) => 
          event.title?.toLowerCase().includes(query.toLowerCase()) ||
          event.text?.toLowerCase().includes(query.toLowerCase()) ||
          event.description?.toLowerCase().includes(query.toLowerCase())
        );

        const searchResult = {
          ...searchData,
          data: filteredEvents
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Calendar events matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_holidays_by_year":
        const { year } = args;
        const yearHolidaysResponse = await fetch(`${BASE_URL}/holidays`);
        const yearHolidaysData = await yearHolidaysResponse.json();
        
        if (!yearHolidaysData.data || !yearHolidaysData.data.holidays) {
          throw new Error("Invalid response format from holidays API");
        }

        const yearHolidays = yearHolidaysData.data.holidays.filter((holiday: any) => {
          const holidayYear = new Date(holiday.date).getFullYear();
          return holidayYear === year;
        });

        const yearResult = {
          ...yearHolidaysData,
          data: {
            ...yearHolidaysData.data,
            holidays: yearHolidays
          }
        };

        const processedYearData = addLocalTimeToResponse(yearResult);
        
        return {
          content: [{
            type: "text",
            text: `University holidays for ${year} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedYearData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown calendar tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/classes.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";

const BASE_URL = "https://content.osu.edu/v2/classes";

export const classTools: Tool[] = [
  {
    name: "search_classes",
    description: "Search for OSU classes by keyword, subject, instructor, etc.",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search query - can be course title, subject, instructor name, building, etc."
        },
        term: {
          type: "string",
          description: "Term code (e.g. 1162 for Spring 2016, 1164 for Summer 2016, 1168 for Autumn 2016)",
          pattern: "^\\d{4}$"
        },
        campus: {
          type: "string", 
          description: "Campus code (e.g. COL for Columbus, LMA for Lima)",
          enum: ["COL", "LMA", "MAN", "MRN", "NWK"]
        },
        subject: {
          type: "string",
          description: "Subject code (e.g. CSE, MATH, ENGR)"
        },
        academic_career: {
          type: "string",
          description: "Academic career level",
          enum: ["UGRD", "GRAD", "DENT", "LAW", "MED", "VET"]
        },
        academic_program: {
          type: "string",
          description: "Academic program code (e.g. ENG, ASC, AGR)"
        },
        component: {
          type: "string",
          description: "Class component type",
          enum: ["LEC", "LAB", "REC", "SEM", "IND", "CLN", "FLD"]
        },
        catalog_number: {
          type: "string",
          description: "Catalog number range (e.g. 1xxx, 2xxx, 3xxx, 4xxx, 5xxx+)"
        },
        instruction_mode: {
          type: "string",
          description: "Instruction mode",
          enum: ["P", "DL", "BL"]
        },
        page: {
          type: "number",
          description: "Page number for pagination (default: 1)",
          minimum: 1
        }
      },
      required: ["query"]
    }
  }
];

export async function handleClassTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "search_classes":
        const {
          query,
          term,
          campus,
          subject,
          academic_career,
          academic_program, 
          component,
          catalog_number,
          instruction_mode,
          page = 1
        } = args;

        const params = new URLSearchParams();
        params.append("q", query);
        params.append("p", page.toString());
        
        if (term) params.append("term", term);
        if (campus) params.append("campus", campus);
        if (subject) params.append("subject", subject);
        if (academic_career) params.append("academic-career", academic_career);
        if (academic_program) params.append("academic-program", academic_program);
        if (component) params.append("component", component);
        if (catalog_number) params.append("catalog-number", catalog_number);
        if (instruction_mode) params.append("instruction-mode", instruction_mode);

        const response = await fetch(`${BASE_URL}/search?${params}`);
        const data = await response.json();
        
        return {
          content: [{
            type: "text",
            text: `Class search results for "${query}":\n${JSON.stringify(data, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown class tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/dining.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/api/v1/dining";

export const diningTools: Tool[] = [
  {
    name: "get_dining_locations",
    description: "Get all OSU dining locations with basic information",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "get_dining_locations_with_menus",
    description: "Get all OSU dining locations with menu section information",
    inputSchema: {
      type: "object", 
      properties: {},
      required: []
    }
  },
  {
    name: "get_dining_menu",
    description: "Get detailed menu items for a specific dining location section",
    inputSchema: {
      type: "object",
      properties: {
        section_id: {
          type: "number",
          description: "Section ID from the location menu (found in get_dining_locations_with_menus response)"
        }
      },
      required: ["section_id"]
    }
  }
];

export async function handleDiningTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_dining_locations":
        const locationsResponse = await fetch(`${BASE_URL}/locations`);
        const locationsData = await locationsResponse.json();
        const processedLocationsData = addLocalTimeToResponse(locationsData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Dining Locations (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedLocationsData, null, 2)}`
          }]
        };

      case "get_dining_locations_with_menus":
        const locationsMenusResponse = await fetch(`${BASE_URL}/locations/menus`);
        const locationsMenusData = await locationsMenusResponse.json();
        const processedLocationsMenusData = addLocalTimeToResponse(locationsMenusData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Dining Locations with Menu Information (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedLocationsMenusData, null, 2)}`
          }]
        };

      case "get_dining_menu":
        const { section_id } = args;
        if (!section_id || typeof section_id !== 'number') {
          throw new Error('Section ID must be a valid number');
        }

        const menuResponse = await fetch(`${BASE_URL}/full/menu/section/${section_id}`);
        const menuData = await menuResponse.json();
        const processedMenuData = addLocalTimeToResponse(menuData);
        
        return {
          content: [{
            type: "text",
            text: `Menu for Section ${section_id} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedMenuData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown dining tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/directory.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu";

export const directoryTools: Tool[] = [
  {
    name: "get_university_directory",
    description: "Get the university directory information",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_people",
    description: "Search for people in the OSU directory by first and/or last name",
    inputSchema: {
      type: "object",
      properties: {
        firstname: {
          type: "string",
          description: "First name to search for"
        },
        lastname: {
          type: "string",
          description: "Last name to search for"
        }
      },
      required: []
    }
  }
];

export async function handleDirectoryTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_university_directory":
        const directoryResponse = await fetch(`${BASE_URL}/v3/managed-json/universityDirectory`);
        const directoryData = await directoryResponse.json();
        const processedDirectoryData = addLocalTimeToResponse(directoryData);
        
        return {
          content: [{
            type: "text",
            text: `University Directory (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedDirectoryData, null, 2)}`
          }]
        };

      case "search_people":
        const { firstname, lastname } = args;
        
        if (!firstname && !lastname) {
          throw new Error("At least one of firstname or lastname must be provided");
        }

        const searchParams = new URLSearchParams();
        if (firstname) searchParams.append('firstname', firstname);
        if (lastname) searchParams.append('lastname', lastname);
        
        const searchResponse = await fetch(`${BASE_URL}/v2/people/search?${searchParams.toString()}`);
        const searchData = await searchResponse.json();
        const processedSearchData = addLocalTimeToResponse(searchData);
        
        return {
          content: [{
            type: "text",
            text: `People search results${firstname ? ` (firstname: ${firstname})` : ''}${lastname ? ` (lastname: ${lastname})` : ''} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown directory tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/events.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2";

export const eventsTools: Tool[] = [
  {
    name: "get_campus_events",
    description: "Get information about all campus events",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_campus_events",
    description: "Search for campus events by title or description",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for event title or description"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_events_by_tag",
    description: "Find events by specific tags or categories",
    inputSchema: {
      type: "object",
      properties: {
        tag: {
          type: "string",
          description: "Tag or category to filter events by"
        }
      },
      required: ["tag"]
    }
  },
  {
    name: "get_events_by_location",
    description: "Find events at a specific location",
    inputSchema: {
      type: "object",
      properties: {
        location: {
          type: "string",
          description: "Location to search for events"
        }
      },
      required: ["location"]
    }
  },
  {
    name: "get_events_by_date_range",
    description: "Find events within a specific date range",
    inputSchema: {
      type: "object",
      properties: {
        start_date: {
          type: "string",
          description: "Start date in YYYY-MM-DD format"
        },
        end_date: {
          type: "string",
          description: "End date in YYYY-MM-DD format"
        }
      },
      required: ["start_date", "end_date"]
    }
  }
];

export async function handleEventsTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_campus_events":
        const eventsResponse = await fetch(`${BASE_URL}/events`);
        const eventsData = await eventsResponse.json();
        const processedEventsData = addLocalTimeToResponse(eventsData);
        
        return {
          content: [{
            type: "text",
            text: `Campus Events (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedEventsData, null, 2)}`
          }]
        };

      case "search_campus_events":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/events`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data || !searchData.data.events) {
          throw new Error("Invalid response format from events API");
        }

        const filteredEvents = searchData.data.events.filter((event: any) => 
          event.title?.toLowerCase().includes(query.toLowerCase()) ||
          event.description?.toLowerCase().includes(query.toLowerCase()) ||
          event.content?.toLowerCase().includes(query.toLowerCase())
        );

        const searchResult = {
          ...searchData,
          data: {
            ...searchData.data,
            events: filteredEvents
          }
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Events matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_events_by_tag":
        const { tag } = args;
        const tagResponse = await fetch(`${BASE_URL}/events`);
        const tagData = await tagResponse.json();
        
        if (!tagData.data || !tagData.data.events) {
          throw new Error("Invalid response format from events API");
        }

        const tagEvents = tagData.data.events.filter((event: any) => 
          event.tags?.some((eventTag: string) => 
            eventTag.toLowerCase().includes(tag.toLowerCase())
          )
        );

        const tagResult = {
          ...tagData,
          data: {
            ...tagData.data,
            events: tagEvents
          }
        };

        const processedTagData = addLocalTimeToResponse(tagResult);
        
        return {
          content: [{
            type: "text",
            text: `Events with tag "${tag}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedTagData, null, 2)}`
          }]
        };

      case "get_events_by_location":
        const { location } = args;
        const locationResponse = await fetch(`${BASE_URL}/events`);
        const locationData = await locationResponse.json();
        
        if (!locationData.data || !locationData.data.events) {
          throw new Error("Invalid response format from events API");
        }

        const locationEvents = locationData.data.events.filter((event: any) => 
          event.location?.toLowerCase().includes(location.toLowerCase())
        );

        const locationResult = {
          ...locationData,
          data: {
            ...locationData.data,
            events: locationEvents
          }
        };

        const processedLocationData = addLocalTimeToResponse(locationResult);
        
        return {
          content: [{
            type: "text",
            text: `Events at "${location}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedLocationData, null, 2)}`
          }]
        };

      case "get_events_by_date_range":
        const { start_date, end_date } = args;
        const dateResponse = await fetch(`${BASE_URL}/events`);
        const dateData = await dateResponse.json();
        
        if (!dateData.data || !dateData.data.events) {
          throw new Error("Invalid response format from events API");
        }

        const startDate = new Date(start_date);
        const endDate = new Date(end_date);

        const dateEvents = dateData.data.events.filter((event: any) => {
          if (!event.startDate) return false;
          
          const eventDate = new Date(event.startDate);
          return eventDate >= startDate && eventDate <= endDate;
        });

        const dateResult = {
          ...dateData,
          data: {
            ...dateData.data,
            events: dateEvents
          }
        };

        const processedDateData = addLocalTimeToResponse(dateResult);
        
        return {
          content: [{
            type: "text",
            text: `Events from ${start_date} to ${end_date} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedDateData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown events tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/foodtrucks.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/foodtruck";

export const foodtruckTools: Tool[] = [
  {
    name: "get_foodtruck_events",
    description: "Get information about all food truck events on campus",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_foodtrucks",
    description: "Search for food trucks by name or cuisine type",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for food truck name or cuisine type"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_foodtrucks_by_location",
    description: "Find food trucks at a specific location",
    inputSchema: {
      type: "object",
      properties: {
        location: {
          type: "string",
          description: "Location to search for food trucks"
        }
      },
      required: ["location"]
    }
  }
];

export async function handleFoodtruckTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_foodtruck_events":
        const eventsResponse = await fetch(`${BASE_URL}/events`);
        const eventsData = await eventsResponse.json();
        const processedEventsData = addLocalTimeToResponse(eventsData);
        
        return {
          content: [{
            type: "text",
            text: `Food Truck Events (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedEventsData, null, 2)}`
          }]
        };

      case "search_foodtrucks":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/events`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data || !searchData.data.events) {
          throw new Error("Invalid response format from foodtruck events API");
        }

        const filteredEvents = searchData.data.events.filter((event: any) => 
          event.name?.toLowerCase().includes(query.toLowerCase()) ||
          event.cuisineTypes?.some((cuisine: string) => 
            cuisine.toLowerCase().includes(query.toLowerCase())
          )
        );

        const searchResult = {
          ...searchData,
          data: {
            ...searchData.data,
            events: filteredEvents
          }
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Food trucks matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_foodtrucks_by_location":
        const { location } = args;
        const locationResponse = await fetch(`${BASE_URL}/events`);
        const locationData = await locationResponse.json();
        
        if (!locationData.data || !locationData.data.events) {
          throw new Error("Invalid response format from foodtruck events API");
        }

        const locationEvents = locationData.data.events.filter((event: any) => 
          event.location?.address?.toLowerCase().includes(location.toLowerCase()) ||
          event.location?.name?.toLowerCase().includes(location.toLowerCase())
        );

        const locationResult = {
          ...locationData,
          data: {
            ...locationData.data,
            events: locationEvents
          }
        };

        const processedLocationData = addLocalTimeToResponse(locationResult);
        
        return {
          content: [{
            type: "text",
            text: `Food trucks at "${location}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedLocationData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown foodtruck tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/index.ts

```typescript
#!/usr/bin/env node

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";

import { athleticsTools, handleAthleticsTool } from "./athletics.js";
import { busTools, handleBusTool } from "./bus.js";
import { buildingTools, handleBuildingTool } from "./buildings.js";
import { calendarTools, handleCalendarTool } from "./calendar.js";
import { classTools, handleClassTool } from "./classes.js";
import { diningTools, handleDiningTool } from "./dining.js";
import { directoryTools, handleDirectoryTool } from "./directory.js";
import { eventsTools, handleEventsTool } from "./events.js";
import { foodtruckTools, handleFoodtruckTool } from "./foodtrucks.js";
import { libraryTools, handleLibraryTool } from "./library.js";
import { merchantTools, handleMerchantTool } from "./merchants.js";
import { parkingTools, handleParkingTool } from "./parking.js";
import { recsportsTools, handleRecsportsTool } from "./recsports.js";
import { studentorgTools, handleStudentorgTool } from "./studentorgs.js";

const server = new Server(
  {
    name: "osu-mcp-server",
    version: "1.0.0",
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

const allTools = [
  ...athleticsTools,
  ...busTools,
  ...buildingTools,
  ...calendarTools,
  ...classTools, 
  ...diningTools,
  ...directoryTools,
  ...eventsTools,
  ...foodtruckTools,
  ...libraryTools,
  ...merchantTools,
  ...parkingTools,
  ...recsportsTools,
  ...studentorgTools
];

server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: allTools,
  };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  try {
    if (athleticsTools.some(tool => tool.name === name)) {
      return await handleAthleticsTool(name, args || {});
    }
    
    if (busTools.some(tool => tool.name === name)) {
      return await handleBusTool(name, args || {});
    }
    
    if (buildingTools.some(tool => tool.name === name)) {
      return await handleBuildingTool(name, args || {});
    }
    
    if (calendarTools.some(tool => tool.name === name)) {
      return await handleCalendarTool(name, args || {});
    }
    
    if (classTools.some(tool => tool.name === name)) {
      return await handleClassTool(name, args || {});
    }
    
    if (diningTools.some(tool => tool.name === name)) {
      return await handleDiningTool(name, args || {});
    }
    
    if (directoryTools.some(tool => tool.name === name)) {
      return await handleDirectoryTool(name, args || {});
    }
    
    if (eventsTools.some(tool => tool.name === name)) {
      return await handleEventsTool(name, args || {});
    }
    
    if (foodtruckTools.some(tool => tool.name === name)) {
      return await handleFoodtruckTool(name, args || {});
    }
    
    if (libraryTools.some(tool => tool.name === name)) {
      return await handleLibraryTool(name, args || {});
    }
    
    if (merchantTools.some(tool => tool.name === name)) {
      return await handleMerchantTool(name, args || {});
    }
    
    if (parkingTools.some(tool => tool.name === name)) {
      return await handleParkingTool(name, args || {});
    }
    
    if (recsportsTools.some(tool => tool.name === name)) {
      return await handleRecsportsTool(name, args || {});
    }
    
    if (studentorgTools.some(tool => tool.name === name)) {
      return await handleStudentorgTool(name, args || {});
    }

    throw new Error(`Unknown tool: ${name}`);
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
});

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("OSU MCP Server running on stdio");
}

main().catch((error) => {
  console.error("Server error:", error);
  process.exit(1);
});
```

### mcp-server/src/library.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/library";

export const libraryTools: Tool[] = [
  {
    name: "get_library_locations",
    description: "Get information about all OSU library locations including addresses, hours, and contact details",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_library_locations",
    description: "Search for library locations by name",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for library name"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_library_rooms",
    description: "Get information about all available library study rooms for reservation",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_library_rooms",
    description: "Search for library study rooms by name or location",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for room name or location"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_rooms_by_capacity",
    description: "Find library study rooms that can accommodate a specific number of people",
    inputSchema: {
      type: "object",
      properties: {
        min_capacity: {
          type: "number",
          description: "Minimum number of people the room should accommodate"
        },
        max_capacity: {
          type: "number",
          description: "Maximum number of people (optional)"
        }
      },
      required: ["min_capacity"]
    }
  },
  {
    name: "get_rooms_with_amenities",
    description: "Find library study rooms that have specific amenities",
    inputSchema: {
      type: "object",
      properties: {
        amenities: {
          type: "array",
          items: {
            type: "string",
            enum: ["whiteboard", "HDTV", "video conferencing", "computer", "projector"]
          },
          description: "List of required amenities"
        }
      },
      required: ["amenities"]
    }
  }
];

export async function handleLibraryTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_library_locations":
        const locationsResponse = await fetch(`${BASE_URL}/locations`);
        const locationsData = await locationsResponse.json();
        const processedLocationsData = addLocalTimeToResponse(locationsData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Library Locations (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedLocationsData, null, 2)}`
          }]
        };

      case "search_library_locations":
        const { query } = args;
        const searchLocationsResponse = await fetch(`${BASE_URL}/locations`);
        const searchLocationsData = await searchLocationsResponse.json();
        
        if (!searchLocationsData.data || !searchLocationsData.data.locations) {
          throw new Error("Invalid response format from library locations API");
        }

        const filteredLocations = searchLocationsData.data.locations.filter((location: any) => 
          location.name?.toLowerCase().includes(query.toLowerCase())
        );

        const searchLocationsResult = {
          ...searchLocationsData,
          data: {
            ...searchLocationsData.data,
            locations: filteredLocations
          }
        };

        const processedSearchLocationsData = addLocalTimeToResponse(searchLocationsResult);
        
        return {
          content: [{
            type: "text",
            text: `Library locations matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchLocationsData, null, 2)}`
          }]
        };

      case "get_library_rooms":
        const roomsResponse = await fetch(`${BASE_URL}/roomreservation/api/v1/rooms`);
        const roomsData = await roomsResponse.json();
        const processedRoomsData = addLocalTimeToResponse(roomsData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Library Study Rooms (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedRoomsData, null, 2)}`
          }]
        };

      case "search_library_rooms":
        const { query: roomQuery } = args;
        const searchRoomsResponse = await fetch(`${BASE_URL}/roomreservation/api/v1/rooms`);
        const searchRoomsData = await searchRoomsResponse.json();
        
        if (!searchRoomsData.data || !searchRoomsData.data.rooms) {
          throw new Error("Invalid response format from library rooms API");
        }

        const filteredRooms = searchRoomsData.data.rooms.filter((room: any) => 
          room.roomName?.toLowerCase().includes(roomQuery.toLowerCase()) ||
          room.location?.toLowerCase().includes(roomQuery.toLowerCase())
        );

        const searchRoomsResult = {
          ...searchRoomsData,
          data: {
            ...searchRoomsData.data,
            rooms: filteredRooms
          }
        };

        const processedSearchRoomsData = addLocalTimeToResponse(searchRoomsResult);
        
        return {
          content: [{
            type: "text",
            text: `Library rooms matching "${roomQuery}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchRoomsData, null, 2)}`
          }]
        };

      case "get_rooms_by_capacity":
        const { min_capacity, max_capacity } = args;
        const capacityRoomsResponse = await fetch(`${BASE_URL}/roomreservation/api/v1/rooms`);
        const capacityRoomsData = await capacityRoomsResponse.json();
        
        if (!capacityRoomsData.data || !capacityRoomsData.data.rooms) {
          throw new Error("Invalid response format from library rooms API");
        }

        const roomsByCapacity = capacityRoomsData.data.rooms.filter((room: any) => {
          const roomMaxCapacity = room.capacity?.maximum || 0;
          const meetsMinCapacity = roomMaxCapacity >= min_capacity;
          const meetsMaxCapacity = max_capacity ? roomMaxCapacity <= max_capacity : true;
          return meetsMinCapacity && meetsMaxCapacity;
        });

        const capacityRoomsResult = {
          ...capacityRoomsData,
          data: {
            ...capacityRoomsData.data,
            rooms: roomsByCapacity
          }
        };

        const processedCapacityRoomsData = addLocalTimeToResponse(capacityRoomsResult);
        
        return {
          content: [{
            type: "text",
            text: `Library rooms with capacity ${min_capacity}${max_capacity ? `-${max_capacity}` : '+'} people (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedCapacityRoomsData, null, 2)}`
          }]
        };

      case "get_rooms_with_amenities":
        const { amenities } = args;
        const amenitiesRoomsResponse = await fetch(`${BASE_URL}/roomreservation/api/v1/rooms`);
        const amenitiesRoomsData = await amenitiesRoomsResponse.json();
        
        if (!amenitiesRoomsData.data || !amenitiesRoomsData.data.rooms) {
          throw new Error("Invalid response format from library rooms API");
        }

        const roomsWithAmenities = amenitiesRoomsData.data.rooms.filter((room: any) => {
          if (!room.amenities || !Array.isArray(room.amenities)) {
            return false;
          }
          
          return amenities.every((requiredAmenity: string) =>
            room.amenities.some((roomAmenity: any) =>
              roomAmenity.name?.toLowerCase().includes(requiredAmenity.toLowerCase()) ||
              roomAmenity.toLowerCase?.().includes(requiredAmenity.toLowerCase())
            )
          );
        });

        const amenitiesRoomsResult = {
          ...amenitiesRoomsData,
          data: {
            ...amenitiesRoomsData.data,
            rooms: roomsWithAmenities
          }
        };

        const processedAmenitiesRoomsData = addLocalTimeToResponse(amenitiesRoomsResult);
        
        return {
          content: [{
            type: "text",
            text: `Library rooms with amenities [${amenities.join(', ')}] (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedAmenitiesRoomsData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown library tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/merchants.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2";

export const merchantTools: Tool[] = [
  {
    name: "get_buckid_merchants",
    description: "Get information about all merchants that accept BuckID",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_merchants",
    description: "Search for merchants by name or category",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for merchant name or category"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_merchants_by_food_type",
    description: "Find merchants by food/cuisine type",
    inputSchema: {
      type: "object",
      properties: {
        food_type: {
          type: "string",
          description: "Food or cuisine type to search for"
        }
      },
      required: ["food_type"]
    }
  },
  {
    name: "get_merchants_with_meal_plan",
    description: "Find merchants that accept meal plans",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  }
];

export async function handleMerchantTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_buckid_merchants":
        const merchantsResponse = await fetch(`${BASE_URL}/merchants`);
        const merchantsData = await merchantsResponse.json();
        const processedMerchantsData = addLocalTimeToResponse(merchantsData);
        
        return {
          content: [{
            type: "text",
            text: `BuckID Merchants (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedMerchantsData, null, 2)}`
          }]
        };

      case "search_merchants":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/merchants`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data || !searchData.data.merchants) {
          throw new Error("Invalid response format from merchants API");
        }

        const filteredMerchants = searchData.data.merchants.filter((merchant: any) => 
          merchant.title?.toLowerCase().includes(query.toLowerCase()) ||
          merchant.categories?.some((category: string) => 
            category.toLowerCase().includes(query.toLowerCase())
          )
        );

        const searchResult = {
          ...searchData,
          data: {
            ...searchData.data,
            merchants: filteredMerchants
          }
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Merchants matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_merchants_by_food_type":
        const { food_type } = args;
        const foodTypeResponse = await fetch(`${BASE_URL}/merchants`);
        const foodTypeData = await foodTypeResponse.json();
        
        if (!foodTypeData.data || !foodTypeData.data.merchants) {
          throw new Error("Invalid response format from merchants API");
        }

        const foodTypeMerchants = foodTypeData.data.merchants.filter((merchant: any) => 
          merchant.foodTypes?.some((type: string) => 
            type.toLowerCase().includes(food_type.toLowerCase())
          )
        );

        const foodTypeResult = {
          ...foodTypeData,
          data: {
            ...foodTypeData.data,
            merchants: foodTypeMerchants
          }
        };

        const processedFoodTypeData = addLocalTimeToResponse(foodTypeResult);
        
        return {
          content: [{
            type: "text",
            text: `Merchants with food type "${food_type}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedFoodTypeData, null, 2)}`
          }]
        };

      case "get_merchants_with_meal_plan":
        const mealPlanResponse = await fetch(`${BASE_URL}/merchants`);
        const mealPlanData = await mealPlanResponse.json();
        
        if (!mealPlanData.data || !mealPlanData.data.merchants) {
          throw new Error("Invalid response format from merchants API");
        }

        const mealPlanMerchants = mealPlanData.data.merchants.filter((merchant: any) => 
          merchant.hasMealPlan === true
        );

        const mealPlanResult = {
          ...mealPlanData,
          data: {
            ...mealPlanData.data,
            merchants: mealPlanMerchants
          }
        };

        const processedMealPlanData = addLocalTimeToResponse(mealPlanResult);
        
        return {
          content: [{
            type: "text",
            text: `Merchants accepting meal plans (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedMealPlanData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown merchant tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/parking.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/parking/garages";

export const parkingTools: Tool[] = [
  {
    name: "get_parking_availability",
    description: "Get real-time parking availability for all OSU parking garages",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  }
];

export async function handleParkingTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_parking_availability":
        const response = await fetch(`${BASE_URL}/availability`);
        const data = await response.json();
        const processedData = addLocalTimeToResponse(data);
        
        return {
          content: [{
            type: "text",
            text: `OSU Parking Garage Availability (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown parking tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/recsports.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v3";

export const recsportsTools: Tool[] = [
  {
    name: "get_recsports_facilities",
    description: "Get information about all OSU recreation sports facilities including hours, availability, and events",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_recsports_facilities",
    description: "Search for recreation sports facilities by name or abbreviation",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for facility name or abbreviation"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_facility_details",
    description: "Get detailed information about a specific recreation sports facility",
    inputSchema: {
      type: "object",
      properties: {
        facility_id: {
          type: "string",
          description: "Facility ID to get details for"
        }
      },
      required: ["facility_id"]
    }
  },
  {
    name: "get_facility_hours",
    description: "Get current operating hours and open/closed status for all recreation facilities",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "get_facility_events",
    description: "Get scheduled events for recreation sports facilities",
    inputSchema: {
      type: "object",
      properties: {
        facility_id: {
          type: "string",
          description: "Optional facility ID to filter events for a specific facility"
        }
      },
      required: []
    }
  }
];

export async function handleRecsportsTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_recsports_facilities":
        const facilitiesResponse = await fetch(`${BASE_URL}/recsports`);
        const facilitiesData = await facilitiesResponse.json();
        const processedFacilitiesData = addLocalTimeToResponse(facilitiesData);
        
        return {
          content: [{
            type: "text",
            text: `OSU Recreation Sports Facilities (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedFacilitiesData, null, 2)}`
          }]
        };

      case "search_recsports_facilities":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/recsports`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data || !searchData.data.facilities) {
          throw new Error("Invalid response format from recsports API");
        }

        const filteredFacilities = searchData.data.facilities.filter((facility: any) => 
          facility.name?.toLowerCase().includes(query.toLowerCase()) ||
          facility.abbreviation?.toLowerCase().includes(query.toLowerCase())
        );

        const searchResult = {
          ...searchData,
          data: {
            ...searchData.data,
            facilities: filteredFacilities
          }
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Recreation facilities matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_facility_details":
        const { facility_id } = args;
        const detailsResponse = await fetch(`${BASE_URL}/recsports`);
        const detailsData = await detailsResponse.json();
        
        if (!detailsData.data || !detailsData.data.facilities) {
          throw new Error("Invalid response format from recsports API");
        }

        const facility = detailsData.data.facilities.find((f: any) => 
          f.id === facility_id
        );

        if (!facility) {
          throw new Error(`Facility with ID "${facility_id}" not found`);
        }

        const facilityResult = {
          ...detailsData,
          data: {
            ...detailsData.data,
            facilities: [facility]
          }
        };

        const processedFacilityData = addLocalTimeToResponse(facilityResult);
        
        return {
          content: [{
            type: "text",
            text: `Details for Facility ${facility_id} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedFacilityData, null, 2)}`
          }]
        };

      case "get_facility_hours":
        const hoursResponse = await fetch(`${BASE_URL}/recsports`);
        const hoursData = await hoursResponse.json();
        
        if (!hoursData.data || !hoursData.data.facilities) {
          throw new Error("Invalid response format from recsports API");
        }

        const hoursInfo = hoursData.data.facilities.map((facility: any) => ({
          id: facility.id,
          name: facility.name,
          abbreviation: facility.abbreviation,
          hours: facility.hours,
          isOpen: facility.hours?.isOpen || false
        }));

        const hoursResult = {
          ...hoursData,
          data: {
            ...hoursData.data,
            facilities: hoursInfo
          }
        };

        const processedHoursData = addLocalTimeToResponse(hoursResult);
        
        return {
          content: [{
            type: "text",
            text: `Recreation facility hours (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedHoursData, null, 2)}`
          }]
        };

      case "get_facility_events":
        const { facility_id: eventsFacilityId } = args || {};
        const eventsResponse = await fetch(`${BASE_URL}/recsports`);
        const eventsData = await eventsResponse.json();
        
        if (!eventsData.data || !eventsData.data.facilities) {
          throw new Error("Invalid response format from recsports API");
        }

        let facilitiesWithEvents = eventsData.data.facilities;

        if (eventsFacilityId) {
          facilitiesWithEvents = facilitiesWithEvents.filter((facility: any) => 
            facility.id === eventsFacilityId
          );
          
          if (facilitiesWithEvents.length === 0) {
            throw new Error(`Facility with ID "${eventsFacilityId}" not found`);
          }
        }

        const eventsInfo = facilitiesWithEvents.map((facility: any) => ({
          id: facility.id,
          name: facility.name,
          events: facility.events || []
        })).filter((facility: any) => facility.events.length > 0);

        const eventsResult = {
          ...eventsData,
          data: {
            ...eventsData.data,
            facilities: eventsInfo
          }
        };

        const processedEventsData = addLocalTimeToResponse(eventsResult);
        
        return {
          content: [{
            type: "text",
            text: `Recreation facility events${eventsFacilityId ? ` for facility ${eventsFacilityId}` : ''} (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedEventsData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown recsports tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/studentorgs.ts

```typescript
import { Tool } from "@modelcontextprotocol/sdk/types.js";
import { addLocalTimeToResponse, getCurrentEasternTime } from "./utils.js";

const BASE_URL = "https://content.osu.edu/v2/student-org";

export const studentorgTools: Tool[] = [
  {
    name: "get_student_organizations",
    description: "Get information about all student organizations",
    inputSchema: {
      type: "object",
      properties: {},
      required: []
    }
  },
  {
    name: "search_student_orgs",
    description: "Search for student organizations by name or keywords",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search term for organization name or keywords"
        }
      },
      required: ["query"]
    }
  },
  {
    name: "get_orgs_by_type",
    description: "Find student organizations by type or category",
    inputSchema: {
      type: "object",
      properties: {
        org_type: {
          type: "string",
          description: "Organization type or category to search for"
        }
      },
      required: ["org_type"]
    }
  },
  {
    name: "get_orgs_by_career_level",
    description: "Find organizations for specific career levels (undergraduate, graduate, professional)",
    inputSchema: {
      type: "object",
      properties: {
        career_level: {
          type: "string",
          description: "Career level: undergraduate, graduate, or professional",
          enum: ["undergraduate", "graduate", "professional"]
        }
      },
      required: ["career_level"]
    }
  }
];

export async function handleStudentorgTool(name: string, args: any): Promise<any> {
  try {
    switch (name) {
      case "get_student_organizations":
        const orgsResponse = await fetch(`${BASE_URL}/all`);
        const orgsData = await orgsResponse.json();
        const processedOrgsData = addLocalTimeToResponse(orgsData);
        
        return {
          content: [{
            type: "text",
            text: `Student Organizations (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedOrgsData, null, 2)}`
          }]
        };

      case "search_student_orgs":
        const { query } = args;
        const searchResponse = await fetch(`${BASE_URL}/all`);
        const searchData = await searchResponse.json();
        
        if (!searchData.data || !searchData.data.organizations) {
          throw new Error("Invalid response format from student organizations API");
        }

        const filteredOrgs = searchData.data.organizations.filter((org: any) => 
          org.name?.toLowerCase().includes(query.toLowerCase()) ||
          org.purposeStatement?.toLowerCase().includes(query.toLowerCase()) ||
          org.keywords?.some((keyword: string) => 
            keyword.toLowerCase().includes(query.toLowerCase())
          )
        );

        const searchResult = {
          ...searchData,
          data: {
            ...searchData.data,
            organizations: filteredOrgs
          }
        };

        const processedSearchData = addLocalTimeToResponse(searchResult);
        
        return {
          content: [{
            type: "text",
            text: `Student organizations matching "${query}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedSearchData, null, 2)}`
          }]
        };

      case "get_orgs_by_type":
        const { org_type } = args;
        const typeResponse = await fetch(`${BASE_URL}/all`);
        const typeData = await typeResponse.json();
        
        if (!typeData.data || !typeData.data.organizations) {
          throw new Error("Invalid response format from student organizations API");
        }

        const typeOrgs = typeData.data.organizations.filter((org: any) => 
          org.makeUp?.toLowerCase().includes(org_type.toLowerCase()) ||
          org.secondaryMakeUp?.toLowerCase().includes(org_type.toLowerCase())
        );

        const typeResult = {
          ...typeData,
          data: {
            ...typeData.data,
            organizations: typeOrgs
          }
        };

        const processedTypeData = addLocalTimeToResponse(typeResult);
        
        return {
          content: [{
            type: "text",
            text: `Student organizations of type "${org_type}" (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedTypeData, null, 2)}`
          }]
        };

      case "get_orgs_by_career_level":
        const { career_level } = args;
        const careerResponse = await fetch(`${BASE_URL}/all`);
        const careerData = await careerResponse.json();
        
        if (!careerData.data || !careerData.data.organizations) {
          throw new Error("Invalid response format from student organizations API");
        }

        const careerOrgs = careerData.data.organizations.filter((org: any) => 
          org.career?.toLowerCase().includes(career_level.toLowerCase())
        );

        const careerResult = {
          ...careerData,
          data: {
            ...careerData.data,
            organizations: careerOrgs
          }
        };

        const processedCareerData = addLocalTimeToResponse(careerResult);
        
        return {
          content: [{
            type: "text",
            text: `Student organizations for ${career_level} students (Retrieved at ${getCurrentEasternTime()} Eastern Time):\n${JSON.stringify(processedCareerData, null, 2)}`
          }]
        };

      default:
        throw new Error(`Unknown student organization tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [{
        type: "text",
        text: `Error: ${error instanceof Error ? error.message : String(error)}`
      }],
      isError: true
    };
  }
}
```

### mcp-server/src/utils.ts

```typescript
/**
 * Utility functions for the OSU MCP Server
 */

/**
 * Convert UTC timestamp to Eastern Time (Columbus, Ohio timezone)
 * Handles both EST (UTC-5) and EDT (UTC-4) automatically
 */
export function utcToEasternTime(utcTimestamp: string): string {
  try {
    const utcDate = new Date(utcTimestamp);
    
    // Convert to Eastern Time using Intl.DateTimeFormat
    const easternTime = utcDate.toLocaleString('en-US', {
      timeZone: 'America/New_York',
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: true
    });
    
    return easternTime;
  } catch (error) {
    // Return original timestamp if conversion fails
    return utcTimestamp;
  }
}

/**
 * Format timestamp for display with both UTC and Eastern Time
 */
export function formatTimestamp(utcTimestamp: string): string {
  const easternTime = utcToEasternTime(utcTimestamp);
  return `${easternTime} (Eastern Time) | UTC: ${utcTimestamp}`;
}

/**
 * Process API response to add local time fields
 */
export function addLocalTimeToResponse(data: any): any {
  if (!data || typeof data !== 'object') {
    return data;
  }

  // Handle arrays
  if (Array.isArray(data)) {
    return data.map(item => addLocalTimeToResponse(item));
  }

  // Process object
  const processed = { ...data };
  
  // Common timestamp fields to convert
  const timestampFields = [
    'updated', 'lastUpdated', 'lastModified', 
    'startTime', 'endTime', 'timestamp',
    'arrivalTime', 'departureTime'
  ];

  for (const field of timestampFields) {
    if (processed[field] && typeof processed[field] === 'string') {
      // Add Eastern Time version
      processed[`${field}_eastern`] = utcToEasternTime(processed[field]);
      processed[`${field}_formatted`] = formatTimestamp(processed[field]);
    }
  }

  // Recursively process nested objects
  for (const key in processed) {
    if (processed[key] && typeof processed[key] === 'object') {
      processed[key] = addLocalTimeToResponse(processed[key]);
    }
  }

  return processed;
}

/**
 * Get current Eastern Time
 */
export function getCurrentEasternTime(): string {
  return new Date().toLocaleString('en-US', {
    timeZone: 'America/New_York',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hour12: true
  });
}
```

### mcp-server/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true,
    "esModuleInterop": true,
    "allowJs": true,
    "strict": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "./build",
    "rootDir": "./src",
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "build"]
}
```

### scripts/osu-fetch.mjs

```
#!/usr/bin/env node

const SERVICE_BASE_URLS = {
  athletics: "https://content.osu.edu/v3/athletics",
  bus: "https://content.osu.edu/v2/bus",
  buildings: "https://content.osu.edu/v2/api",
  calendar: "https://content.osu.edu/v2/calendar",
  classes: "https://content.osu.edu/v2/classes",
  dining: "https://content.osu.edu/v2/api/v1/dining",
  directory: "https://content.osu.edu",
  events: "https://content.osu.edu/v2",
  foodtrucks: "https://content.osu.edu/v2/foodtruck",
  library: "https://content.osu.edu/v2/library",
  merchants: "https://content.osu.edu/v2",
  parking: "https://content.osu.edu/v2/parking/garages",
  recsports: "https://content.osu.edu/v3",
  studentorgs: "https://content.osu.edu/v2/student-org",
};

function printHelp(exitCode = 0) {
  const services = Object.keys(SERVICE_BASE_URLS).sort().join(", ");
  // eslint-disable-next-line no-console
  console.log(`
osu-fetch.mjs - Fetch JSON from OSU Content APIs

Usage:
  node ohio-state-api/scripts/osu-fetch.mjs <url> [--param k=v ...] [--extract a.b.c] [--timeout-ms 15000]
  node ohio-state-api/scripts/osu-fetch.mjs --service <name> --path <path> [--param k=v ...] [--extract a.b.c] [--timeout-ms 15000]

Options:
  --service <name>     One of: ${services}
  --path <path>        Path appended to the service base URL (leading '/' optional)
  --param k=v          Add a query parameter (repeatable)
  --extract a.b.c      Print only the JSON subtree at the given dot path
  --timeout-ms <n>     Request timeout in milliseconds (default: 15000)
  -h, --help           Show this help
`.trim());
  process.exit(exitCode);
}

function parseArgs(argv) {
  const args = {
    url: null,
    service: null,
    path: null,
    params: [],
    extract: null,
    timeoutMs: 15000,
  };

  const positionals = [];
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (token === "-h" || token === "--help") {
      printHelp(0);
    } else if (token === "--service") {
      args.service = argv[++i] ?? null;
    } else if (token === "--path") {
      args.path = argv[++i] ?? null;
    } else if (token === "--param") {
      const value = argv[++i] ?? "";
      args.params.push(value);
    } else if (token === "--extract") {
      args.extract = argv[++i] ?? null;
    } else if (token === "--timeout-ms") {
      const value = Number(argv[++i]);
      if (!Number.isFinite(value) || value <= 0) {
        throw new Error(`--timeout-ms must be a positive number (got ${String(value)})`);
      }
      args.timeoutMs = value;
    } else if (token.startsWith("-")) {
      throw new Error(`Unknown option: ${token}`);
    } else {
      positionals.push(token);
    }
  }

  if (positionals.length > 0) {
    args.url = positionals[0];
  }

  return args;
}

function buildUrl({ url, service, path, params }) {
  let finalUrl = url;

  if (!finalUrl) {
    if (!service || !path) {
      throw new Error("Provide either <url> or both --service and --path.");
    }
    const base = SERVICE_BASE_URLS[service];
    if (!base) {
      throw new Error(`Unknown service '${service}'. Use --help to see valid services.`);
    }
    // Treat --path as relative to the service base URL.
    // If the user provides "/locations", strip the leading slash so it doesn't
    // clobber the base path (URL resolution would otherwise jump to origin).
    const baseWithSlash = base.endsWith("/") ? base : `${base}/`;
    const normalizedPath = path.startsWith("/") ? path.slice(1) : path;
    finalUrl = new URL(normalizedPath, baseWithSlash).toString();
  } else if (!finalUrl.startsWith("http://") && !finalUrl.startsWith("https://")) {
    throw new Error(`URL must start with http(s):// (got ${finalUrl})`);
  }

  const u = new URL(finalUrl);
  for (const p of params) {
    const idx = p.indexOf("=");
    if (idx <= 0) {
      throw new Error(`--param must be k=v (got ${p})`);
    }
    u.searchParams.set(p.slice(0, idx), p.slice(idx + 1));
  }
  return u;
}

function extractDotPath(value, dotPath) {
  if (!dotPath) return value;
  const parts = dotPath.split(".").filter(Boolean);
  let current = value;
  for (const part of parts) {
    if (current == null) return null;
    if (Array.isArray(current)) {
      const idx = Number(part);
      current = Number.isInteger(idx) ? current[idx] : null;
    } else if (typeof current === "object") {
      current = current[part];
    } else {
      return null;
    }
  }
  return current;
}

async function main() {
  const argv = process.argv.slice(2);
  if (argv.length === 0) {
    printHelp(1);
  }

  const args = parseArgs(argv);
  const url = buildUrl(args);

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), args.timeoutMs);

  try {
    let res;
    try {
      res = await fetch(url, {
        method: "GET",
        headers: { accept: "application/json" },
        signal: controller.signal,
      });
    } catch (err) {
      const causeMsg =
        err && typeof err === "object" && "cause" in err && err.cause && typeof err.cause === "object" && "message" in err.cause
          ? ` (${String(err.cause.message)})`
          : "";
      // eslint-disable-next-line no-console
      console.error(`Network error fetching ${url.toString()}: ${err?.message || String(err)}${causeMsg}`);
      process.exit(1);
      return;
    }

    const contentType = res.headers.get("content-type") || "";
    const isJson = contentType.includes("application/json") || contentType.includes("+json");

    if (!res.ok) {
      const body = await res.text().catch(() => "");
      const snippet = body.length > 2000 ? `${body.slice(0, 2000)}\n…(truncated)…` : body;
      // eslint-disable-next-line no-console
      console.error(`HTTP ${res.status} ${res.statusText} for ${url.toString()}`);
      if (snippet) {
        // eslint-disable-next-line no-console
        console.error(snippet);
      }
      process.exit(2);
    }

    const data = isJson ? await res.json() : await res.text();
    const extracted = extractDotPath(data, args.extract);

    // eslint-disable-next-line no-console
    console.log(
      typeof extracted === "string"
        ? extracted
        : JSON.stringify(extracted, null, 2)
    );
  } finally {
    clearTimeout(timeout);
  }
}

main().catch((err) => {
  const msg = err?.name === "AbortError" ? "Request timed out." : (err?.message || String(err));
  // eslint-disable-next-line no-console
  console.error(`Error: ${msg}`);
  process.exit(1);
});
```

