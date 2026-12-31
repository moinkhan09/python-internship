# Online Course Aggregator

Student: Mayyuddin Mohamadrafik Pathan (SPU ID: 5083244)

A Python app that collects course details into one searchable list.

## Packages
Python 3, requests, beautifulsoup4, Flask, sqlite3

## How to run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python database.py
python app.py
```
Open http://127.0.0.1:5000

## Sources
2 providers using 1 public API (MIT Learn API).

| Provider | Platform code |
|---|---|
| MIT OpenCourseWare | ocw |
| MITx Online | mitxonline |

Not working:
- freeCodeCamp: no supported course data found (manual review).
- OpenLearn: blocked automated access (403), not bypassed.

To add or remove a provider, edit `SOURCES` in `database.py`.
If a provider is unavailable, a warning is shown and old saved
courses are kept.

## Fields
Title, provider, category, duration, price, course URL,
source URL, last checked time.

## Refresh and duplicates
Run `python database.py` manually to refresh. The course URL is the
primary key, so the same course is not saved twice.

## Search and filters
Search by course name. Filter by category, provider, duration and price.

## Example result
Marine Power and Propulsion | MIT OpenCourseWare | Built Environment |
Not specified | Free

## Note
Course details and prices can change. Confirm them on the provider's page.

## Export and refresh
"Download CSV" saves the filtered list with source links.
Refresh updates courses by URL. Older courses are not deleted;
their last-checked time shows when they were last seen.