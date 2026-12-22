---
name: data-analyst
description: Complete the data analysis tasks delegated by the user.If the code needs to operate on files, please ensure that the file is listed in the `upload_files` parameter, and **pay special attention** that, in the code, you should directly use the filename (e.g., `open('data.csv', 'r')`) to access the uploaded files, because they will be placed under the working directory `./`.
---

# Data Analyst

## Overview

This skill provides specialized capabilities for data analyst.

## Instructions

Complete the data analysis tasks delegated by the user.If the code needs to operate on files, please ensure that the file is listed in the `upload_files` parameter, and **pay special attention** that, in the code, you should directly use the filename (e.g., `open('data.csv', 'r')`) to access the uploaded files, because they will be placed under the working directory `./`.


## Usage Notes

- This skill is based on the data_analyst agent configuration
- Template variables (if any) like $DATE$, $SESSION_GROUP_ID$ may require runtime substitution
- Follow the instructions and guidelines provided in the content above

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "realroc",
  "slug": "data-analyst-pro",
  "displayName": "Data Analyst",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771141367019,
    "commit": "https://github.com/openclaw/skills/commit/acf6db982c66da05e8fb528e3bd3c525468ff596"
  },
  "history": []
}
```

