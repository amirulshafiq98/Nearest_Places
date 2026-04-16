
![Banner](assets/banner_1.jpg)

# Proximity Mapper (Web Version)

A web-based version of my Excel [Location Mapper](https://github.com/amirulshafiq98/Work-Stuff/blob/main/Location%20Mapper/README.md), built using FastAPI.  
This version allows users to upload a structured workbook, process location matching, and download the results as an Excel file.

---

## What This Tool Does

This tool automates the process of calculating distances between locations using Singapore postal codes and the [OneMap API](https://www.onemap.gov.sg)

Compared to the original Excel-based version, this implementation:

| Feature | Description |
|---|---|
| ✅ File Upload | Users upload a completed Excel template instead of interacting directly with Excel |
| ✅ API-Based Processing | Backend processes data using FastAPI instead of a local `.exe` trigger |
| ✅ OneMap API Integration | Retrieves latitude/longitude coordinates based on postal codes |
| ✅ Automatic Data Cleaning | Standardises postal codes into valid 6-digit format |
| ✅ Top-N Matching | Identifies the closest centres for each participant based on the [**Haversine Formula**](https://en.wikipedia.org/wiki/Haversine_formula) |
| ✅ In-Memory Caching | Avoids repeated API calls for duplicate postal codes within a run |
| ✅ Automated Testing | Core logic validated using pytest |
| ✅ CI Pipeline | Tests automatically run on every push via GitHub Actions |

---

## Workflow

![FastAPI Frontend](assets/UI.png)

1. Download the template file  
2. Fill in participant and building data  
3. Upload the file through the web interface  
4. Backend processes the data:
   - validation
   - cleaning
   - geocoding
   - distance calculation  
5. A processed Excel file is returned automatically  

---

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the server:

uvicorn main:app --reload

Open in browser:

http://127.0.0.1:8000

---

## Tech Stack

- Python (Pandas, Requests)
- FastAPI (API layer)
- Pytest (testing)
- GitHub Actions (CI)
- OpenPyXL (Excel handling)

---

## Key Improvements from Previous Version

This project builds on the original Excel-based proximity checker by introducing:

- Conversion from standalone script → API-based pipeline  
- File-based input/output instead of Excel button triggers  
- In-memory caching to optimise repeated geocoding calls  
- Automated testing for core processing logic  
- CI pipeline to validate code changes  

---

## Notes

- Internet connection is required to access the OneMap API  
- Only valid 6-digit Singapore postal codes are supported  
- Distance is calculated using straight-line (Haversine) distance  
- Each run is independent (no data is stored after processing)  