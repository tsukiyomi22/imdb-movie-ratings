**Find IMDB Movie Ratings**
==========================

A Python project to fetch movie ratings from IMDB API.

**Description**
---------------

Fetches movie ratings from the Internet Movie Database (IMDB) API and stores them in a CSV file for easy analysis.

**Features**
------------

*   Fetches movie ratings from the IMDB API
*   Stores ratings in a CSV file
*   Handles pagination to fetch all available data

**Installation**
---------------

```bash
pip install -r requirements.txt
```

**Usage Examples**
-----------------

### 1. Run the script

```python
python find_imdb_ratings.py
```

This will download all available movie ratings and store them in a CSV file named `imdb_ratings.csv`.

### 2. Specify a specific page number

```python
python find_imdb_ratings.py --page 5
```

This will fetch ratings from the 5th page of results.

### 3. Save ratings to a different file

```python
python find_imdb_ratings.py -o ratings.json
```

This will store the ratings in a JSON file instead of a CSV file.

**Project Requirements**
-----------------------

*   Python 3.x
*   `requests` library for API calls
*   `pandas` library for data manipulation

**License**
----------

MIT License. See LICENSE file for details.