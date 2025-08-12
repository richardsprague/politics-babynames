# Baby Names Political Analysis

A Python data analysis project that examines baby name popularity patterns across US states and correlates them with political party affiliation based on 2024 presidential election results.

## Overview

This project analyzes Social Security Administration (SSA) baby name data to determine whether certain names are more popular in Democratic or Republican states. For each name, it identifies the top 10 states by popularity rate and counts how many lean Democratic vs Republican.

## Prerequisites

- Python 3.7 or higher
- Internet connection (for downloading SSA data)

## Setup Instructions

### 1. Clone or Download the Project

If you received this as a zip file, extract it. If it's a git repository:
```bash
git clone <repository-url>
cd babynames
```

### 2. Create a Virtual Environment

Create a new virtual environment to isolate project dependencies:

**On macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` appear in your terminal prompt, indicating the virtual environment is active.

### 3. Install Dependencies

Install the required Python packages:
```bash
pip install -r requirements.txt
```

This will install:
- `pandas` (data manipulation and analysis)
- `requests` (HTTP requests for downloading data)

### 4. Run the Analysis

Execute the main script:
```bash
python script.py
```

The script will:
1. Automatically download the SSA baby names data (if not already present)
2. Extract and process the data
3. Start an interactive query interface

## Usage

Once running, you can enter any baby name to see its political leaning:

```
Enter a name to check (or 'quit' to exit):
> Emma
Emma: Democratic states: 6, Republican states: 4 (among top 10 popularity states).

> Liam
Liam: Democratic states: 3, Republican states: 7 (among top 10 popularity states).

> quit
```

## How It Works

### Data Sources

**Baby Names Data (Automatically Downloaded)**
- Source: Social Security Administration (SSA)
- URL: https://www.ssa.gov/oact/babynames/namesbystate.zip
- Content: Official state-by-state baby name data for 2024
- Update Method: Automatically downloaded when script runs

**Political Data (Hardcoded in Script)**
- Source: Allegedly based on presidency.ucsb.edu 2024 election results
- Content: 2024 presidential election winners by state (Harris=D, Trump=R)
- Update Method: Manually entered in the script's `state_party` dictionary
- **Important**: The election results are hardcoded and not dynamically updated. Users should verify accuracy if using for research purposes.

### Analysis Method
1. Downloads and extracts SSA data from `https://www.ssa.gov/oact/babynames/namesbystate.zip`
2. Filters names that appear in at least 10 states (for statistical significance)
3. For each name, calculates popularity rate as: `name_count / total_births_in_state`
4. Identifies top 10 states by popularity rate (with volume as tie-breaker)
5. Counts how many of those top 10 states lean Democratic vs Republican

### Project Structure
```
babynames/
├── script.py           # Main analysis script
├── requirements.txt    # Python dependencies
├── CLAUDE.md          # Development instructions
├── README.md          # This file
├── namesbystate.zip   # Downloaded SSA data (auto-created)
└── namesbystate/      # Extracted data directory (auto-created)
```

## Data Files

The script automatically manages data downloads:
- `namesbystate.zip`: SSA data archive (downloaded automatically)
- `namesbystate/`: Extracted state-specific data files (created automatically)

## Deactivating the Virtual Environment

When you're done working on the project, deactivate the virtual environment:
```bash
deactivate
```

## Troubleshooting

**Issue**: `python` command not found
- **Solution**: Try `python3` instead of `python`

**Issue**: Virtual environment activation fails
- **Solution**: Ensure you're in the correct directory and Python is properly installed

**Issue**: Network/download errors
- **Solution**: Check internet connection; the script requires access to ssa.gov

**Issue**: Name not found
- **Solution**: The name must appear in at least 10 states in 2024 SSA data to be analyzed